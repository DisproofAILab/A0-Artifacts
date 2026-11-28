#!/usr/bin/env python3
"""Validate private grade.json files against their report and exact Answerbook case."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
try:
    from .reviewed_taxonomy import reviewed_taxonomy_errors
except ImportError:
    from reviewed_taxonomy import reviewed_taxonomy_errors


class GradeError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise GradeError(message)


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def check_schema(value, schema, where='$'):
    """Validate the small JSON Schema vocabulary used by output.schema.json."""
    if 'anyOf' in schema:
        for candidate in schema['anyOf']:
            try:
                check_schema(value, candidate, where)
                return
            except GradeError:
                pass
        raise GradeError(f'{where}: no allowed type matched')
    if 'const' in schema:
        require(type(value) is type(schema['const']) and value == schema['const'], f'{where}: wrong constant')
    if 'enum' in schema:
        require(value in schema['enum'], f'{where}: invalid enum')
    kind = schema.get('type')
    if kind == 'null':
        require(value is None, f'{where}: expected null')
    elif kind == 'object':
        require(isinstance(value, dict), f'{where}: expected object')
        require(set(schema.get('required', [])) <= set(value), f'{where}: missing required fields')
        if schema.get('additionalProperties') is False:
            require(set(value) <= set(schema['properties']), f'{where}: unknown fields')
        for key, item in value.items():
            if key in schema.get('properties', {}):
                check_schema(item, schema['properties'][key], f'{where}.{key}')
    elif kind == 'array':
        require(isinstance(value, list), f'{where}: expected array')
        require(len(value) >= schema.get('minItems', 0), f'{where}: too few items')
        for index, item in enumerate(value):
            check_schema(item, schema['items'], f'{where}[{index}]')
    elif kind == 'string':
        require(isinstance(value, str), f'{where}: expected string')
        require(len(value.strip()) >= schema.get('minLength', 0), f'{where}: empty string')
        if 'pattern' in schema:
            require(re.fullmatch(schema['pattern'], value) is not None, f'{where}: invalid string pattern')
    elif kind == 'number':
        require(number(value), f'{where}: expected finite number')
        if 'minimum' in schema:
            require(value >= schema['minimum'], f'{where}: below minimum')
        if 'exclusiveMinimum' in schema:
            require(value > schema['exclusiveMinimum'], f'{where}: below exclusive minimum')
        if 'maximum' in schema:
            require(value <= schema['maximum'], f'{where}: above maximum')


def unique_index(items, key, label):
    result = {}
    for item in items:
        value = item[key]
        require(value not in result, f'{label}: duplicate {value}')
        result[value] = item
    return result


def close(a, b):
    return number(a) and number(b) and math.isclose(a, b, rel_tol=0, abs_tol=1e-9)


def validate_grade(grade, report, case, report_sha256, case_sha256, schema=None):
    if schema is None:
        schema = json.loads(Path(__file__).with_name('output.schema.json').read_text())
    check_schema(grade, schema)
    for error in reviewed_taxonomy_errors(case):
        require(False, error)
    require(grade['case_id'] == case['case_id'], 'case_id mismatch')
    require(grade['report_sha256'] == report_sha256, 'report hash mismatch')
    require(grade['answerbook_case_sha256'] == case_sha256, 'Answerbook case hash mismatch')
    require(case.get('status') != 'draft', 'draft case cannot be scored')
    if 'decision_boundaries_version' in case:
        require(case['decision_boundaries_version'] == 1, 'unknown boundary-format version')
    expected_issues = unique_index(report['issues'], 'issue_id', 'source issues')
    findings = unique_index(grade['findings'], 'issue_id', 'findings')
    require(set(findings) == set(expected_issues), 'incomplete or extra finding coverage')
    expected_routes = unique_index([r for r in case['accepted_routes'] if r.get('status', 'accepted') == 'accepted'], 'route_id', 'case routes')
    routes = unique_index(grade['routes'], 'route_id', 'routes')
    require(set(routes) == set(expected_routes), 'incomplete or extra route coverage')
    boundaries = unique_index(case.get('decision_boundaries', []) + case.get('false_positive_boundaries', []), 'boundary_id', 'boundaries')
    claim_support = {rid: set() for rid in routes}
    pending = bool(grade['pending_questions'])
    for iid, finding in findings.items():
        require(finding['taxonomy'] == expected_issues[iid].get('taxonomy'),
                f'{iid}: source taxonomy must be preserved exactly')
        unique_index(finding['claims'], 'claim_id', f'{iid} claims')
        for claim in finding['claims']:
            label = f"{iid}/{claim['claim_id']}"
            correctness, credit = claim['correctness'], claim['credit']
            refs = claim['route_ids']
            require(len(refs) == len(set(refs)) and set(refs) <= set(routes), f'{label}: invalid route references')
            is_pending = correctness == 'pending' or credit == 'pending'
            pending |= is_pending
            require((claim['pending_question'] is not None) == is_pending, f'{label}: pending question does not match status')
            if correctness == 'pending':
                require(credit in ['pending', 'none'], f'{label}: unresolved correctness has final credit')
            elif correctness == 'false_positive':
                require(credit == 'none', f'{label}: false positive must have no credit')
            elif correctness == 'uncertain':
                require(credit == 'none', f'{label}: uncertain claim cannot support credit')
            if credit in ['accepted', 'partial', 'supported_noncredit']:
                require(correctness == 'supported', f'{label}: credit requires supported correctness')
            if credit in ['accepted', 'partial']:
                require(bool(refs), f'{label}: positive credit has no route')
                for rid in refs:
                    claim_support[rid].add(iid)
            if correctness != 'pending':
                require(bool(claim['evidence']), f'{label}: settled correctness needs evidence')
            if 'false_positive_reason' in claim:
                require(correctness == 'false_positive', f'{label}: reason requires confirmed false positive')
            bid = claim['boundary_id']
            if bid is not None:
                require(bid in boundaries, f'{label}: unknown boundary')
                boundary = boundaries[bid]
                decision = boundary.get('decision')
                if 'false_positive_reason' in boundary:
                    require(claim.get('false_positive_reason') == boundary['false_positive_reason'], f'{label}: false-positive reason mismatch')
                if decision == 'false_positive':
                    require(correctness == 'false_positive' and credit == 'none', f'{label}: false-positive boundary mismatch')
                elif decision == 'supported_noncredit':
                    require(correctness == 'supported' and credit == 'supported_noncredit', f'{label}: noncredit boundary mismatch')
                # A legacy boundary has no reliable scientific label to infer.
    totals = dict.fromkeys(['critical', 'medium', 'low'], 0.0)
    for rid, result in routes.items():
        route = expected_routes[rid]
        severity = {'major': 'medium', 'minor': 'low'}.get(route['severity'], route['severity'])
        require(result['severity'] == severity, f'{rid}: severity mismatch')
        refs = result['supporting_issue_ids']
        require(len(refs) == len(set(refs)) and set(refs) <= set(findings), f'{rid}: invalid supporting issues')
        if result['coverage'] != 'pending':
            require(set(refs) == claim_support[rid], f'{rid}: claim/route support mismatch')
        else:
            require(claim_support[rid] <= set(refs), f'{rid}: missing known claim support')
        expected_nodes = unique_index(route['scoring']['nodes'], 'node_id', f'{rid} case nodes')
        nodes = unique_index(result['nodes'], 'node_id', f'{rid} nodes')
        require(set(nodes) == set(expected_nodes), f'{rid}: incomplete or extra nodes')
        route_pending = result['coverage'] == 'pending'
        for nid, node in nodes.items():
            require(close(node['weight'], expected_nodes[nid]['weight']), f'{rid}/{nid}: weight mismatch')
            status, score, weight = node['status'], node['score'], node['weight']
            if status == 'pending':
                require(score is None, f'{rid}/{nid}: pending score must be null')
                require(route_pending, f'{rid}: scored route has pending node')
            elif status == 'pass':
                require(close(score, weight), f'{rid}/{nid}: pass must earn full weight')
            elif status in ['fail', 'blocked']:
                require(close(score, 0), f'{rid}/{nid}: failed/blocked score must be zero')
            else:
                require(number(score) and 0 < score < weight, f'{rid}/{nid}: partial score outside range')
        if route_pending:
            require(result['score'] is None, f'{rid}: pending route score must be null')
            pending = True
            continue
        if result['coverage'] == 'not_reported':
            require(not refs, f'{rid}: unreported route has supporting issues')
            require(all(close(n['score'], 0) for n in nodes.values()), f'{rid}: unreported route has node credit')
        else:
            require(bool(refs), f'{rid}: matched route needs support')
        paths = route['scoring'].get('alternative_paths') or {'all': list(nodes)}
        scores = []
        supported_nodes = set()
        for path, ids in paths.items():
            require(bool(ids) and len(ids) == len(set(ids)) and set(ids) <= set(nodes), f'{rid}/{path}: invalid path')
            # Shared nodes may be established by a different alternative. Apply
            # prerequisites within each path, propagating blocked credit before
            # comparing paths; never borrow a prerequisite from another path.
            effective = {n: nodes[n]['score'] for n in ids}
            changed = True
            while changed:
                changed = False
                for edge in route['scoring'].get('edges', []):
                    source, target = edge['from'], edge['to']
                    if source in effective and target in effective and effective[source] == 0 and effective[target] > 0:
                        effective[target] = 0
                        changed = True
            supported_nodes.update(n for n, score in effective.items() if score > 0)
            scores.append(sum(effective.values()) / sum(nodes[n]['weight'] for n in ids))
        require(all(n in supported_nodes for n, node in nodes.items() if node['score'] > 0),
                f'{rid}: credited node has failed prerequisite in every applicable path')
        require(close(result['score'], max(scores)), f'{rid}: route arithmetic mismatch')
        totals[severity] += result['score']
    if pending:
        require(grade['review_status'] == 'in_progress', 'complete review contains pending judgments')
        require(grade['severity_scores'] is None, 'pending review must not claim final totals')
    elif grade['severity_scores'] is not None:
        require(all(close(grade['severity_scores'][s], v) for s, v in totals.items()), 'severity totals mismatch')
    if grade['review_status'] == 'complete':
        require(grade['severity_scores'] is not None, 'complete review needs final totals')
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--grades-root', type=Path, required=True)
    parser.add_argument('--case', type=Path, required=True)
    parser.add_argument('--require-reviewed-taxonomy', action='store_true',
                        help='Reject unclassified routes in a completed taxonomy re-audit.')
    args = parser.parse_args()
    raw_case = args.case.read_bytes()
    case = json.loads(raw_case)
    for error in reviewed_taxonomy_errors(case, require_complete=args.require_reviewed_taxonomy):
        require(False, error)
    paths = sorted(args.grades_root.rglob('grade.json'))
    require(bool(paths), 'no grade.json files found')
    count = 0
    for path in paths:
        grade = json.loads(path.read_text())
        if grade.get('case_id') != case['case_id']:
            continue
        raw_report = path.with_name('findings.json').read_bytes()
        try:
            validate_grade(grade, json.loads(raw_report), case, hashlib.sha256(raw_report).hexdigest(), hashlib.sha256(raw_case).hexdigest())
        except GradeError as error:
            raise GradeError(f'{path}: {error}') from error
        count += 1
    require(count > 0, 'no grades matched the supplied case')
    print(f'{count} grades verified against {case["case_id"]}; schema, coverage, references, hashes, and score arithmetic passed.')
    print('Scientific judgments and partial-credit amounts still require review.')


if __name__ == '__main__':
    try:
        main()
    except (GradeError, OSError, KeyError, json.JSONDecodeError) as error:
        raise SystemExit(f'Grade validation failed: {error}')
