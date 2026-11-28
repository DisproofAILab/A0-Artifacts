#!/usr/bin/env python3
"""Prepare isolated fixed-reference grading inputs and validate a grade offline."""
import argparse
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit

from reviewed_taxonomy import reviewed_taxonomy_errors
from verify_grades import GradeError, check_schema, number, require, unique_index, validate_grade


PACKAGE = Path(__file__).resolve().parent
PROFILES = ('reviewed', 'historical-training')
PACKAGE_FILES = ('grade.py', 'verify_grades.py', 'reviewed_taxonomy.py', 'taxonomy.json',
                 'output.schema.json', 'report.schema.json', 'prompt.md', 'review-principles.md',
                 'README.md', 'source-provenance.json')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def inside(root, relative):
    path = (root / relative).resolve()
    require(path.is_relative_to(root.resolve()), f'path leaves its input root: {relative}')
    return path


def validate_reference(case, profile='reviewed'):
    require(profile in PROFILES, f'unknown reference profile: {profile}')
    require(isinstance(case, dict), 'reference must be an object')
    require(isinstance(case.get('case_id'), str) and case['case_id'], 'reference needs case_id')
    require(case.get('status') != 'draft', 'draft case cannot be scored')
    require(isinstance(case.get('accepted_routes'), list), 'reference needs accepted_routes')
    if 'decision_boundaries_version' in case:
        require(case['decision_boundaries_version'] == 1, 'unknown boundary-format version')
    for error in reviewed_taxonomy_errors(case, require_complete=profile == 'reviewed'):
        raise GradeError(error)
    routes = unique_index(case['accepted_routes'], 'route_id', 'reference routes')
    for rid, route in routes.items():
        require(route.get('status', 'accepted') == 'accepted', f'{rid}: release route is not accepted')
        require(route['severity'] in ('critical', 'medium', 'low'), f'{rid}: unsupported severity')
        scoring = route['scoring']
        nodes = unique_index(scoring['nodes'], 'node_id', f'{rid} reference nodes')
        require(bool(nodes), f'{rid}: scoring has no nodes')
        for nid, node in nodes.items():
            require(number(node['weight']) and node['weight'] > 0, f'{rid}/{nid}: weight must be positive and finite')
        for edge in scoring.get('edges', []):
            require(edge['from'] in nodes and edge['to'] in nodes, f'{rid}: edge names an unknown node')
        if 'alternative_paths' in scoring:
            require(isinstance(scoring['alternative_paths'], dict) and scoring['alternative_paths'], f'{rid}: empty alternative paths')
            for name, ids in scoring['alternative_paths'].items():
                require(isinstance(ids, list) and ids and len(ids) == len(set(ids)) and set(ids) <= set(nodes), f'{rid}/{name}: invalid alternative path')
    boundaries = unique_index(case.get('decision_boundaries', []) + case.get('false_positive_boundaries', []), 'boundary_id', 'reference boundaries')
    for boundary in case.get('decision_boundaries', []):
        require(boundary['decision'] in ('false_positive', 'supported_noncredit'), f'{boundary["boundary_id"]}: invalid boundary decision')
    return {'case_id': case['case_id'], 'route_count': len(routes), 'boundary_count': len(boundaries), 'profile': profile}


def validate_report(report):
    check_schema(report, read_json(PACKAGE / 'report.schema.json'))
    unique_index(report['issues'], 'issue_id', 'report issues')


def selected_inputs(dataset, case_id, profile):
    index = read_json(dataset / 'index.json')
    entries = unique_index(index['cases'], 'case_id', 'dataset cases')
    require(case_id in entries, f'unknown case_id: {case_id}')
    entry = entries[case_id]
    case_path = inside(dataset, entry['entry'])
    require(digest(case_path) == entry['sha256'], 'dataset index/Answerbook hash mismatch')
    case = read_json(case_path)
    summary = validate_reference(case, profile)
    require(case['case_id'] == case_id, 'dataset index/Answerbook case_id mismatch')
    require(summary['route_count'] == entry['route_count'], 'dataset index/Answerbook route count mismatch')
    if 'paper_source' in case:
        require(case['paper_source'] == {'manifest': 'paper-sources.json', 'case_id': case_id}, 'unexpected paper-source manifest reference')
    sources = read_json(dataset / 'paper-sources.json')
    papers = unique_index(sources['papers'], 'case_id', 'paper sources')
    require(case_id in papers, 'case has no paper sources')
    return entry, case_path, case, papers[case_id], index['dataset']


def local_references(value, base, dataset):
    """Follow explicit relative file links while keeping the published layout."""
    if isinstance(value, dict):
        for key, item in value.items():
            if key != 'paper_source':
                yield from local_references(item, base, dataset)
    elif isinstance(value, list):
        for item in value:
            yield from local_references(item, base, dataset)
    elif isinstance(value, str):
        targets = re.findall(r'\]\(([^)]+)\)', value)
        targets += re.findall(r'^\s*\[[^\]]+\]:\s*(\S+)', value, flags=re.MULTILINE)
        if '\n' not in value and re.fullmatch(r'[^\s\[\]()<>]+\.(?:json|md|txt|py|csv|png|jpe?g|svg|webp|pdf)(?:#.*)?', value):
            targets.append(value)
        for target in targets:
            target = target.strip().strip('<>')
            parsed = urlsplit(target)
            if parsed.scheme or not parsed.path:
                continue
            path = (base / unquote(parsed.path)).resolve()
            if path.is_file() and path.is_relative_to(dataset):
                yield path
            elif target.startswith(('./', '../')) or Path(parsed.path).suffix.lower() in (
                    '.json', '.md', '.txt', '.py', '.csv', '.png', '.jpg', '.jpeg', '.svg', '.webp', '.pdf'):
                raise GradeError(f'unresolved relative reference: {target}')


def prepare(args, *, pdf_dir=None):
    dataset = args.dataset.resolve()
    workspace_path = args.workspace.resolve()
    require(bool(args.report_id.strip()), 'report_id must be nonempty')
    require(not workspace_path.exists(), f'workspace already exists: {workspace_path}')
    require(not workspace_path.is_relative_to(dataset), 'grading workspace must be outside the dataset')
    entry, case_path, case, paper, dataset_name = selected_inputs(dataset, args.case_id, args.profile)
    validate_report(read_json(args.report))
    if args.report_markdown is not None:
        require(args.report_markdown.is_file(), f'report Markdown is not a file: {args.report_markdown}')
    files = {case_path}
    pdf_files = {}
    require('audited_paper' in paper, 'paper sources need an audited_paper role')
    for role in ('audited_paper', 'reference_paper'):
        if role not in paper:
            continue
        source = paper[role]
        pdf = source['pdf']
        sha256 = pdf['sha256']
        require(re.fullmatch(r'[0-9a-f]{64}', sha256), f'{role}: invalid PDF hash')
        require(urlsplit(pdf['url']).scheme in ('http', 'https'), f'{role}: missing public PDF URL')
        require('local_path' not in pdf, f'{role}: local PDF paths belong in a prepared workspace')
        ocr = [source['ocr']] if 'ocr' in source else []
        if pdf_dir is not None or source.get('pdf_required') or not ocr:
            filename = f'{sha256}.pdf'
            require(pdf_dir is not None, f'{role}: supply the exact PDF as {filename} using --pdf-dir')
            pdf_path = inside(pdf_dir, filename)
            require(pdf_path.is_file(), f'{role}: missing PDF in --pdf-dir: {filename}')
            require(digest(pdf_path) == sha256, f'{role}: PDF SHA-256 mismatch: {filename}')
            pdf_files[sha256] = pdf_path
            pdf['local_path'] = f'pdfs/{filename}'
        notice = [source['code_notice']] if 'code_notice' in source else []
        for item in ocr + source.get('assets', []) + source.get('code', []) + notice:
            path = inside(dataset, item['path'])
            require(path.is_file(), f'{role}: missing bundled paper material: {item["path"]}')
            require(digest(path) == item['sha256'], f'{role}: paper material hash mismatch: {item["path"]}')
            files.add(path)
    queue = list(files)
    seen = set()
    while queue:
        current = queue.pop()
        if current in seen:
            continue
        seen.add(current)
        if current.suffix not in ('.json', '.md', '.txt'):
            continue
        content = read_json(current) if current.suffix == '.json' else current.read_text(encoding='utf-8')
        for path in local_references(content, current.parent, dataset):
            files.add(path)
            queue.append(path)
    with stage_workspace(workspace_path) as workspace:
        for path in sorted(files):
            destination = workspace / 'inputs/dataset' / path.relative_to(dataset)
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, destination)
        for sha256, path in pdf_files.items():
            destination = workspace / 'inputs/dataset/pdfs' / f'{sha256}.pdf'
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, destination)
            require(digest(destination) == sha256, f'copied PDF SHA-256 mismatch: {destination.name}')
        write_json(workspace / 'inputs/dataset/paper-sources.json', {'papers': [paper]})
        shutil.copyfile(args.report, workspace / 'inputs/report.json')
        if args.report_markdown is not None:
            shutil.copyfile(args.report_markdown, workspace / 'inputs/report.md')
        (workspace / 'grader').mkdir()
        for name in PACKAGE_FILES:
            shutil.copyfile(PACKAGE / name, workspace / 'grader' / name)
        (workspace / 'results').mkdir()
        manifest = {
            'workflow': 'fixed-reference-grading', 'profile': args.profile,
            'dataset': dataset_name, 'case_id': case['case_id'], 'report_id': args.report_id,
            'case': 'inputs/dataset/' + entry['entry'], 'report': 'inputs/report.json',
            'paper_sources': 'inputs/dataset/paper-sources.json',
            'report_markdown': 'inputs/report.md' if args.report_markdown is not None else None,
            'answerbook_commit': None, 'answerbook_case_sha256': digest(case_path),
            'report_sha256': digest(args.report),
            'input_files': [{'path': str(path.relative_to(workspace)), 'sha256': digest(path)}
                            for path in sorted((workspace / 'inputs').rglob('*')) if path.is_file()],
            'grader_files': [{'path': 'grader/' + name, 'sha256': digest(PACKAGE / name)} for name in PACKAGE_FILES],
            'output': 'results/grade.json',
        }
        write_json(workspace / 'manifest.json', manifest)
        (workspace / 'TASK.md').write_text(
            '# Fixed-reference grading task\n\n'
            'Read `grader/prompt.md`, `grader/review-principles.md`, and `manifest.json`. '
            'Grade the one report against the frozen case and its sources. '
            'Write `results/grade.json` and validate with:\n\n'
            '```sh\npython3 grader/grade.py validate --workspace .\n```\n\n'
            'Keep inputs and the reference unchanged. No model is started by preparation.\n', encoding='utf-8')
    return {'workspace': str(workspace_path), 'case_id': case['case_id'], 'report_id': args.report_id,
            'input_file_count': len(manifest['input_files']), 'profile': args.profile}


@contextmanager
def stage_workspace(destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix='.grader-prepare-', dir=destination.parent) as temporary:
        workspace = Path(temporary) / 'workspace'
        workspace.mkdir()
        yield workspace
        require(not destination.exists(), f'workspace already exists: {destination}')
        workspace.rename(destination)


def validate_workspace(workspace, grade_path=None):
    workspace = workspace.resolve()
    manifest = read_json(workspace / 'manifest.json')
    require(manifest['workflow'] == 'fixed-reference-grading', 'unknown workspace workflow')
    for item in manifest['input_files'] + manifest['grader_files']:
        require(digest(inside(workspace, item['path'])) == item['sha256'], f'frozen file changed: {item["path"]}')
    for item in manifest['grader_files']:
        require(digest(PACKAGE / Path(item['path']).name) == item['sha256'],
                'executing Grader differs from the frozen package; run the copied workspace Grader')
    case_path = inside(workspace, manifest['case'])
    report_path = inside(workspace, manifest['report'])
    case, report = read_json(case_path), read_json(report_path)
    validate_reference(case, manifest['profile'])
    validate_report(report)
    require(digest(case_path) == manifest['answerbook_case_sha256'], 'manifest/Answerbook hash mismatch')
    require(digest(report_path) == manifest['report_sha256'], 'manifest/report hash mismatch')
    grade = read_json(grade_path if grade_path is not None else inside(workspace, manifest['output']))
    require(grade['report_id'] == manifest['report_id'], 'report_id mismatch')
    require(grade['answerbook_commit'] == manifest['answerbook_commit'], 'Answerbook commit mismatch')
    require(grade['case_id'] == manifest['case_id'], 'manifest/grade case_id mismatch')
    validate_grade(grade, report, case, digest(report_path), digest(case_path))
    return {'valid': True, 'case_id': case['case_id'], 'report_id': grade['report_id'],
            'review_status': grade['review_status'], 'severity_scores': grade['severity_scores'],
            'scope': 'schema, exact inputs, coverage, boundaries, taxonomy and scoring arithmetic; scientific judgments still require review'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    create = commands.add_parser('prepare', help='copy one case and report into a new grading workspace')
    create.add_argument('--dataset', type=Path, required=True)
    create.add_argument('--case-id', required=True)
    create.add_argument('--pdf-dir', type=Path, help='supply each selected paper as <recorded-sha256>.pdf')
    create.add_argument('--report', type=Path, required=True, help='original structured report JSON')
    create.add_argument('--report-markdown', type=Path, help='optional original full report')
    create.add_argument('--report-id', required=True)
    create.add_argument('--workspace', type=Path, required=True)
    create.add_argument('--profile', choices=PROFILES, default='reviewed')
    validate = commands.add_parser('validate', help='validate results against frozen workspace inputs')
    validate.add_argument('--workspace', type=Path, required=True)
    validate.add_argument('--grade', type=Path, help='defaults to results/grade.json inside the workspace')
    reference = commands.add_parser('check-reference', help='check a case without running a model')
    reference.add_argument('--case', type=Path, required=True)
    reference.add_argument('--profile', choices=PROFILES, default='reviewed')
    args = parser.parse_args()
    if args.command == 'prepare':
        result = prepare(args, pdf_dir=args.pdf_dir)
    elif args.command == 'validate':
        result = validate_workspace(args.workspace, args.grade)
    else:
        result = validate_reference(read_json(args.case), args.profile)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (GradeError, OSError, KeyError, TypeError, json.JSONDecodeError) as error:
        raise SystemExit(f'Grader failed: {error}')
