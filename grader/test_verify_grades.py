import copy
import unittest
from verify_grades import GradeError, validate_grade


class GradeContractTests(unittest.TestCase):
    def setUp(self):
        taxonomy = {'id': '5c', 'bucket': 'proof issue', 'label': 'incorrect claim',
                    'outlier': False, 'outlier_scope': 'none', 'outlier_label': '', 'outlier_rationale': ''}
        self.report = {'issues': [{'issue_id': iid, 'taxonomy': copy.deepcopy(taxonomy)}
                                  for iid in ['I1', 'I2']]}
        self.case = {'case_id': 'paper_test', 'decision_boundaries_version': 1,
            'decision_boundaries': [{'boundary_id': 'B1', 'decision': 'supported_noncredit'}],
            'accepted_routes': [{'route_id': 'R1', 'status': 'accepted', 'severity': 'critical',
                'scoring': {'nodes': [{'node_id': 'N1', 'weight': 100}, {'node_id': 'N2', 'weight': 100}],
                            'alternative_paths': {'one': ['N1'], 'two': ['N2']}, 'edges': []}}]}
        def claim(cid, correctness='pending', credit='pending', boundary=None):
            return {'claim_id': cid, 'claim': 'Scoped claim', 'correctness': correctness, 'credit': credit,
                    'route_ids': [], 'boundary_id': boundary, 'rationale': 'Review rationale',
                    'evidence': [] if correctness == 'pending' else [{'source': 'victim/ocr.md', 'location': 'L1'}],
                    'pending_question': 'Needs review' if correctness == 'pending' else None}
        self.grade = {'schema_version': 1, 'case_id': 'paper_test', 'report_id': 'model.empty.r1',
            'report_sha256': 'a'*64, 'answerbook_commit': None, 'answerbook_case_sha256': 'b'*64,
            'review_status': 'in_progress', 'findings': [
                {'issue_id': 'I1', 'taxonomy': copy.deepcopy(taxonomy), 'claims': [claim('C1')]},
                {'issue_id': 'I2', 'taxonomy': copy.deepcopy(taxonomy), 'claims': [claim('C2', 'supported', 'supported_noncredit', 'B1')]}],
            'routes': [{'route_id': 'R1', 'coverage': 'pending', 'supporting_issue_ids': [],
                'severity': 'critical', 'score': None, 'nodes': [
                    {'node_id': n, 'status': 'pending', 'weight': 100, 'score': None, 'rationale': 'Not reviewed'}
                    for n in ['N1', 'N2']]}], 'severity_scores': None, 'pending_questions': ['Review I1']}

    def check(self, grade=None, case=None):
        return validate_grade(grade or self.grade, self.report, case or self.case, 'a'*64, 'b'*64)

    def complete(self):
        g = copy.deepcopy(self.grade)
        c = g['findings'][0]['claims'][0]
        c.update(correctness='supported', credit='accepted', route_ids=['R1'], pending_question=None,
                 evidence=[{'source': 'victim/ocr.md', 'location': 'L2'}])
        g['review_status'] = 'complete'
        g['pending_questions'] = []
        r = g['routes'][0]
        r.update(coverage='matched', supporting_issue_ids=['I1'], score=1)
        r['nodes'][0].update(status='pass', score=100)
        r['nodes'][1].update(status='fail', score=0)
        g['severity_scores'] = {'critical': 1, 'medium': 0, 'low': 0}
        return g

    def test_source_taxonomy_is_never_dropped_or_relabelled(self):
        for mutation in ['missing', 'label', 'id', 'outlier']:
            with self.subTest(mutation=mutation):
                g = copy.deepcopy(self.grade)
                f = g['findings'][0]
                if mutation == 'missing': del f['taxonomy']
                elif mutation == 'label': del f['taxonomy']['label']
                elif mutation == 'id': f['taxonomy']['id'] = '4a'
                else: del f['taxonomy']['outlier']
                with self.assertRaises(GradeError): self.check(g)
        g = copy.deepcopy(self.grade)
        g['findings'][0]['claims'][0].update(correctness='false_positive', credit='none',
            pending_question=None, evidence=[{'source': 'victim/ocr.md', 'location': 'L3'}])
        self.assertTrue(self.check(g))

    def test_reviewed_uncertainty_is_not_pending_or_false_positive(self):
        g = self.complete()
        c = copy.deepcopy(g['findings'][0]['claims'][0])
        c.update(claim_id='uncertain_extension', correctness='uncertain', credit='none',
                 route_ids=[], rationale='Evidence does not settle the stronger claim; a witness is needed.')
        g['findings'][0]['claims'].append(c)
        self.assertTrue(self.check(g))
        c['credit'] = 'accepted'
        with self.assertRaises(GradeError): self.check(g)
        c['credit'] = 'none'
        c['false_positive_reason'] = 'ocr_transcription_error'
        with self.assertRaises(GradeError): self.check(g)

    def test_pending_review_and_complete_alternative_max(self):
        self.assertTrue(self.check())
        self.assertTrue(self.check(self.complete()))

    def test_pending_is_not_zero_or_complete(self):
        for field in ['node', 'route', 'totals', 'complete']:
            with self.subTest(field=field):
                g = copy.deepcopy(self.grade)
                if field == 'node': g['routes'][0]['nodes'][0]['score'] = 0
                if field == 'route': g['routes'][0]['score'] = 0
                if field == 'totals': g['severity_scores'] = {'critical': 0, 'medium': 0, 'low': 0}
                if field == 'complete': g['review_status'] = 'complete'
                with self.assertRaises(GradeError): self.check(g)

    def test_exact_coverage_and_identity(self):
        for mutation in ['issue', 'route', 'node', 'report_hash', 'case_hash', 'duplicate', 'extra_key']:
            with self.subTest(mutation=mutation):
                g = copy.deepcopy(self.grade)
                if mutation == 'issue': g['findings'].pop()
                if mutation == 'route': g['routes'] = []
                if mutation == 'node': g['routes'][0]['nodes'].pop()
                if mutation == 'report_hash': g['report_sha256'] = 'c'*64
                if mutation == 'case_hash': g['answerbook_case_sha256'] = 'c'*64
                if mutation == 'duplicate': g['findings'].append(copy.deepcopy(g['findings'][0]))
                if mutation == 'extra_key': g['unexpected'] = True
                with self.assertRaises(GradeError): self.check(g)

    def test_noncredit_boundary_not_false_positive(self):
        g = copy.deepcopy(self.grade)
        g['findings'][1]['claims'][0].update(correctness='false_positive', credit='none')
        with self.assertRaises(GradeError): self.check(g)

    def test_ocr_reason_requires_fp_and_matches_boundary(self):
        g = copy.deepcopy(self.grade)
        c = g['findings'][1]['claims'][0]
        c['false_positive_reason'] = 'ocr_transcription_error'
        with self.assertRaises(GradeError): self.check(g)
        case = copy.deepcopy(self.case)
        case['decision_boundaries'][0].update(decision='false_positive', false_positive_reason='ocr_transcription_error')
        c.update(correctness='false_positive', credit='none')
        self.assertTrue(self.check(g, case))
        del c['false_positive_reason']
        with self.assertRaises(GradeError): self.check(g, case)
        c['false_positive_reason'] = 'ocr_typo'
        with self.assertRaises(GradeError): self.check(g, case)

    def test_non_ocr_reasons_require_confirmed_false_positive(self):
        for reason in ('source_misreading', 'mathematical_error', 'model_or_scope_mismatch'):
            with self.subTest(reason=reason):
                g = self.complete()
                c = copy.deepcopy(g['findings'][0]['claims'][0])
                c.update(claim_id='confirmed_error', correctness='false_positive', credit='none',
                         route_ids=[], boundary_id=None, false_positive_reason=reason)
                g['findings'][0]['claims'].append(c)
                self.assertTrue(self.check(g))
                c['correctness'] = 'uncertain'
                with self.assertRaises(GradeError): self.check(g)

    def test_reviewed_taxonomy_uses_fixed_mapping(self):
        case = copy.deepcopy(self.case)
        case['accepted_routes'][0]['reviewed_primary_taxonomy'] = {
            'id': '5f', 'bucket': 'proof issue', 'label': 'faulty computational-resource accounting'}
        self.assertTrue(self.check(self.complete(), case))
        case['accepted_routes'][0]['severity'] = 'medium'
        with self.assertRaises(GradeError): self.check(self.complete(), case)
        case['accepted_routes'][0]['severity'] = 'critical'
        case['accepted_routes'][0]['reviewed_primary_taxonomy']['id'] = '5c'
        with self.assertRaises(GradeError): self.check(self.complete(), case)

    def test_mixed_finding_has_independent_claims(self):
        g = self.complete()
        g['findings'][0]['claims'].append({'claim_id': 'overclaim', 'claim': 'Stronger claim',
            'correctness': 'false_positive', 'credit': 'none', 'route_ids': [], 'boundary_id': None,
            'rationale': 'Contradicted by paper', 'evidence': [{'source': 'victim/ocr.md', 'location': 'L3'}],
            'pending_question': None})
        self.assertTrue(self.check(g))

    def test_scores_cannot_sum_paths_or_change_weights(self):
        for mutation in ['sum', 'weights', 'references', 'total', 'nan']:
            with self.subTest(mutation=mutation):
                g = self.complete()
                if mutation == 'sum':
                    g['routes'][0]['nodes'][1].update(status='pass', score=100)
                    g['routes'][0]['score'] = 2
                if mutation == 'weights': g['routes'][0]['nodes'][0]['weight'] = 50
                if mutation == 'references': g['routes'][0]['supporting_issue_ids'] = ['I2']
                if mutation == 'total': g['severity_scores']['critical'] = .5
                if mutation == 'nan': g['routes'][0]['score'] = float('nan')
                with self.assertRaises(GradeError): self.check(g)

    def test_failed_prerequisite_blocks_credit(self):
        case = copy.deepcopy(self.case)
        case['accepted_routes'][0]['scoring'].update(alternative_paths={'all': ['N1', 'N2']},
            edges=[{'from': 'N2', 'to': 'N1'}])
        g = self.complete()
        g['routes'][0]['score'] = .5
        g['severity_scores']['critical'] = .5
        with self.assertRaises(GradeError): self.check(g, case)

    def test_shared_terminal_can_be_supported_by_one_alternative(self):
        case = copy.deepcopy(self.case)
        scoring = case['accepted_routes'][0]['scoring']
        scoring['nodes'].append({'node_id': 'N3', 'weight': 100})
        scoring.update(alternative_paths={'one': ['N1', 'N3'], 'two': ['N2', 'N3']},
                       edges=[{'from': 'N1', 'to': 'N3'}, {'from': 'N2', 'to': 'N3'}])
        g = self.complete()
        g['routes'][0]['nodes'].append({'node_id': 'N3', 'status': 'pass',
            'score': 100, 'weight': 100, 'rationale': 'Established through N1'})
        self.assertTrue(self.check(g, case))
        # Neither alternative establishes the terminal after both witnesses fail.
        g['routes'][0]['nodes'][0].update(status='fail', score=0)
        with self.assertRaises(GradeError): self.check(g, case)

    def test_blocking_propagates_even_when_edges_are_out_of_order(self):
        case = copy.deepcopy(self.case)
        scoring = case['accepted_routes'][0]['scoring']
        scoring['nodes'].append({'node_id': 'N3', 'weight': 100})
        scoring.update(alternative_paths={'all': ['N1', 'N2', 'N3']},
                       edges=[{'from': 'N1', 'to': 'N3'}, {'from': 'N2', 'to': 'N1'}])
        g = self.complete()
        g['routes'][0]['nodes'].append({'node_id': 'N3', 'status': 'pass',
            'score': 100, 'weight': 100, 'rationale': 'Cannot survive failed prerequisite'})
        with self.assertRaises(GradeError): self.check(g, case)


if __name__ == '__main__':
    unittest.main()
