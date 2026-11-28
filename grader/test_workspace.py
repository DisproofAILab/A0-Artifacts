import argparse
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from grade import GradeError, PACKAGE, digest, prepare, read_json, validate_reference, validate_workspace, write_json
import test_verify_grades


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='.grader-test-', dir=PACKAGE)
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.dataset = self.root / 'dataset'
        self.dataset.mkdir()
        fixture = test_verify_grades.GradeContractTests()
        fixture.setUp()
        self.report = fixture.report
        self.case = fixture.case
        self.case['accepted_routes'][0]['reviewed_primary_taxonomy'] = {
            'id': '5f', 'bucket': 'proof issue', 'label': 'faulty computational-resource accounting'}
        self.case['reference_reasoning'] = '[Evidence](../evidence/paper_test.md#scope)'
        self.grade = fixture.complete()
        self.pending = fixture.grade
        self.case_path = self.dataset / 'answerbook/paper_test.json'
        self.report_path = self.root / 'report.json'
        self.workspace = self.root / 'workspace'

    def create(self, profile='reviewed', *, report_markdown=None):
        write_json(self.case_path, self.case)
        write_json(self.report_path, self.report)
        ocr = self.dataset / 'papers/paper_test/ocr.md'
        ocr.parent.mkdir(parents=True, exist_ok=True)
        ocr.write_text('# Paper text\nThe exact reviewed claim.\n'
                       r'$[v](i\Re[v] - \Im[v])$ and $[f](x, \beta, K)$ are mathematics.' + '\n')
        evidence = self.dataset / 'evidence/paper_test.md'
        evidence.parent.mkdir(exist_ok=True)
        evidence.write_text('[Target text](../papers/paper_test/ocr.md)\n[Source code](../papers/paper_test/check.py)\n')
        code = ocr.with_name('check.py')
        code.write_text('raise RuntimeError("Evidence must not execute during preparation")\n')
        write_json(self.dataset / 'index.json', {
            'dataset': 'test', 'cases': [{'case_id': 'paper_test', 'entry': 'answerbook/paper_test.json',
                                         'sha256': digest(self.case_path), 'route_count': len(self.case['accepted_routes'])}]})
        write_json(self.dataset / 'paper-sources.json', {'papers': [{
            'case_id': 'paper_test', 'audited_paper': {
                'pdf': {'url': 'https://example.org/paper.pdf', 'sha256': 'c' * 64},
                'ocr': {'path': 'papers/paper_test/ocr.md', 'sha256': digest(ocr)}, 'assets': [],
                'code': [{'native_path': 'check.py', 'path': 'papers/paper_test/check.py', 'sha256': digest(code)}]}}]})
        return prepare(argparse.Namespace(dataset=self.dataset, case_id='paper_test', report=self.report_path,
                                         report_markdown=report_markdown, report_id='test.run1',
                                         workspace=self.workspace, profile=profile))

    def save_grade(self, value=None):
        grade = copy.deepcopy(self.grade if value is None else value)
        manifest = read_json(self.workspace / 'manifest.json')
        for key in ('case_id', 'report_id', 'report_sha256', 'answerbook_case_sha256', 'answerbook_commit'):
            grade[key] = manifest[key]
        write_json(self.workspace / 'results/grade.json', grade)
        return grade

    def test_prepare_and_validate_full_grade_with_transitive_evidence(self):
        before = json.dumps(self.case, sort_keys=True)
        self.create()
        self.save_grade()
        result = validate_workspace(self.workspace)
        self.assertEqual(result['severity_scores'], {'critical': 1, 'medium': 0, 'low': 0})
        self.assertEqual(json.dumps(read_json(self.case_path), sort_keys=True), before)
        self.assertEqual((self.workspace / 'inputs/report.json').read_bytes(), self.report_path.read_bytes())
        self.assertTrue((self.workspace / 'inputs/dataset/evidence/paper_test.md').is_file())
        self.assertTrue((self.workspace / 'inputs/dataset/papers/paper_test/ocr.md').is_file())
        self.assertEqual((self.workspace / 'inputs/dataset/papers/paper_test/check.py').read_bytes(),
                         (self.dataset / 'papers/paper_test/check.py').read_bytes())
        completed = subprocess.run([sys.executable, str(self.workspace / 'grader/grade.py'),
                                    'validate', '--workspace', str(self.workspace)], capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertTrue(json.loads(completed.stdout)['valid'])

    def test_prepare_link_only_roles_requires_exact_local_pdfs(self):
        self.create()
        self.workspace = self.root / 'pdf-workspace'
        pdf_dir = self.root / 'downloads'
        pdf_dir.mkdir()
        origin = self.root / 'original.pdf'
        origin.write_bytes(b'%PDF-1.4\n% fixture\n%%EOF\n')
        pdf_hash = digest(origin)
        audited_name = pdf_hash + '.pdf'
        sources_path = self.dataset / 'paper-sources.json'
        sources = read_json(sources_path)
        paper = sources['papers'][0]
        paper['reference_paper'] = copy.deepcopy(paper['audited_paper'])
        del paper['audited_paper']['ocr']
        paper['audited_paper']['pdf']['sha256'] = pdf_hash
        paper['reference_paper']['pdf']['sha256'] = pdf_hash
        paper['reference_paper']['pdf_required'] = True
        write_json(sources_path, sources)
        (self.dataset / 'evidence/paper_test.md').write_text('[Target PDF](https://example.org/paper.pdf)\n')

        command = [sys.executable, '-B', str(PACKAGE / 'grade.py'), 'prepare',
                   '--dataset', str(self.dataset), '--case-id', 'paper_test', '--report', str(self.report_path),
                   '--report-id', 'test.run1', '--workspace', str(self.workspace)]
        missing_option = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(missing_option.returncode, 0)
        self.assertIn('supply the exact PDF', missing_option.stderr)
        self.assertFalse(self.workspace.exists())

        command.extend(['--pdf-dir', str(pdf_dir)])
        local_pdf = pdf_dir / audited_name
        missing_pdf = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(missing_pdf.returncode, 0)
        self.assertIn(audited_name, missing_pdf.stderr)
        local_pdf.write_bytes(b'wrong edition')
        mismatch = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(mismatch.returncode, 0)
        self.assertIn('PDF SHA-256 mismatch', mismatch.stderr)
        self.assertFalse(self.workspace.exists())

        local_pdf.write_bytes(origin.read_bytes())
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        staged = read_json(self.workspace / 'inputs/dataset/paper-sources.json')['papers'][0]
        for role in ('audited_paper', 'reference_paper'):
            self.assertEqual(staged[role]['pdf']['local_path'], f'pdfs/{audited_name}')
        self.assertEqual(read_json(sources_path), sources)
        copied_pdf = self.workspace / 'inputs/dataset/pdfs' / audited_name
        self.assertEqual(copied_pdf.read_bytes(), origin.read_bytes())
        self.save_grade()
        self.assertTrue(validate_workspace(self.workspace)['valid'])
        copied_pdf.write_bytes(b'tampered')
        with self.assertRaisesRegex(GradeError, 'frozen file changed.*pdfs/'):
            validate_workspace(self.workspace)

    def test_partial_and_single_declared_path(self):
        self.case['accepted_routes'][0]['scoring']['alternative_paths'] = {'one': ['N1']}
        self.grade['findings'][0]['claims'][0]['credit'] = 'partial'
        self.grade['routes'][0].update(coverage='partial', score=0.5)
        self.grade['routes'][0]['nodes'][0].update(status='partial', score=50)
        self.grade['severity_scores']['critical'] = 0.5
        self.create()
        self.save_grade()
        self.assertEqual(validate_workspace(self.workspace)['severity_scores']['critical'], 0.5)

    def test_zero_unreported_and_empty_reference(self):
        self.report['issues'] = []
        self.grade['findings'] = []
        self.grade['routes'][0].update(coverage='not_reported', supporting_issue_ids=[], score=0)
        for node in self.grade['routes'][0]['nodes']:
            node.update(status='fail', score=0)
        self.grade['severity_scores']['critical'] = 0
        self.create()
        self.save_grade()
        self.assertEqual(validate_workspace(self.workspace)['severity_scores']['critical'], 0)
        self.assertEqual(validate_reference({'case_id': 'empty', 'accepted_routes': []})['route_count'], 0)

    def test_empty_reference_can_be_complete(self):
        self.case['accepted_routes'] = []
        self.report['issues'] = []
        self.grade.update(findings=[], routes=[], severity_scores={'critical': 0, 'medium': 0, 'low': 0})
        self.create()
        self.save_grade()
        self.assertEqual(validate_workspace(self.workspace)['review_status'], 'complete')

    def test_pending_retains_null_totals(self):
        self.create()
        self.save_grade(self.pending)
        result = validate_workspace(self.workspace)
        self.assertEqual(result['review_status'], 'in_progress')
        self.assertIsNone(result['severity_scores'])

    def test_input_and_grade_identity_changes_fail(self):
        self.create()
        original = self.save_grade()
        for field in ('report_id', 'answerbook_case_sha256', 'report_sha256', 'answerbook_commit'):
            changed = copy.deepcopy(original)
            changed[field] = 'incorrect'
            write_json(self.workspace / 'results/grade.json', changed)
            with self.subTest(field=field), self.assertRaises(GradeError):
                validate_workspace(self.workspace)
        self.save_grade()
        (self.workspace / 'inputs/report.json').write_text('{}\n')
        with self.assertRaisesRegex(GradeError, 'frozen file changed'):
            validate_workspace(self.workspace)

    def test_historical_training_requires_explicit_profile(self):
        del self.case['accepted_routes'][0]['reviewed_primary_taxonomy']
        with self.assertRaisesRegex(GradeError, 'missing reviewed primary taxonomy'):
            validate_reference(self.case)
        self.create('historical-training')
        self.save_grade()
        self.assertTrue(validate_workspace(self.workspace)['valid'])
        self.assertNotIn('reviewed_primary_taxonomy', read_json(self.case_path)['accepted_routes'][0])

    def test_executing_package_must_match_frozen_package(self):
        self.create()
        self.save_grade()
        copied_readme = self.workspace / 'grader/README.md'
        copied_readme.write_text('Documentation from a different package snapshot.\n')
        manifest = read_json(self.workspace / 'manifest.json')
        for item in manifest['grader_files']:
            if item['path'] == 'grader/README.md':
                item['sha256'] = digest(copied_readme)
        write_json(self.workspace / 'manifest.json', manifest)
        with self.assertRaisesRegex(GradeError, 'executing Grader differs'):
            validate_workspace(self.workspace)

    def test_missing_report_interface_fails_preparation(self):
        del self.report['issues'][0]['taxonomy']
        with self.assertRaises(GradeError):
            self.create()
        self.assertFalse(self.workspace.exists())

    def test_missing_markdown_can_retry_at_same_path(self):
        report_markdown = self.root / 'report.md'
        with self.assertRaisesRegex(GradeError, 'report Markdown is not a file'):
            self.create(report_markdown=report_markdown)
        self.assertFalse(self.workspace.exists())

        report_markdown.write_text('# Report\n')
        result = self.create(report_markdown=report_markdown)
        self.assertEqual(result['workspace'], str(self.workspace.resolve()))
        manifest = read_json(self.workspace / 'manifest.json')
        self.assertEqual(manifest['report_markdown'], 'inputs/report.md')
        self.assertEqual((self.workspace / manifest['report_markdown']).read_bytes(), report_markdown.read_bytes())

    def test_copy_failure_cleans_staging_and_can_retry_at_same_path(self):
        report_markdown = self.root / 'report.md'
        report_markdown.write_text('# Report\n')
        copyfile = shutil.copyfile

        def fail_copying_markdown(source, destination):
            if source == report_markdown:
                self.assertTrue(destination.with_name('report.json').is_file())
                self.assertFalse(self.workspace.exists())
                raise OSError('could not copy report Markdown')
            return copyfile(source, destination)

        with patch('grade.shutil.copyfile', side_effect=fail_copying_markdown):
            with self.assertRaisesRegex(OSError, 'could not copy report Markdown'):
                self.create(report_markdown=report_markdown)
        self.assertEqual(set(self.root.iterdir()), {self.dataset, self.report_path, report_markdown})

        self.create(report_markdown=report_markdown)
        self.assertTrue((self.workspace / 'TASK.md').is_file())
        self.save_grade()
        self.assertTrue(validate_workspace(self.workspace)['valid'])

    def test_draft_is_distinct_from_empty_adopted_reference(self):
        with self.assertRaisesRegex(GradeError, 'draft'):
            validate_reference({'case_id': 'draft', 'status': 'draft', 'accepted_routes': []})


if __name__ == '__main__':
    unittest.main()
