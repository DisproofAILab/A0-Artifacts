"""Check explicit reviewed route classifications, never rewrite source labels."""
import json
from pathlib import Path

ENTRIES = json.loads(Path(__file__).with_name('taxonomy.json').read_text())['entries']


def reviewed_taxonomy_errors(case, require_complete=False):
    for route in case.get('accepted_routes', []):
        label = f"{case.get('case_id')}/{route.get('route_id')}"
        if 'reviewed_primary_taxonomy' not in route:
            if require_complete:
                yield f'{label}: missing reviewed primary taxonomy'
            continue  # Legacy classification still requires individual review.
        primary = route['reviewed_primary_taxonomy']
        if not isinstance(primary, dict) or primary.get('id') not in ENTRIES:
            yield f'{label}: invalid reviewed primary taxonomy'
            continue
        expected = ENTRIES[primary['id']]
        for field in ('bucket', 'label'):
            if primary.get(field) != expected[field]:
                yield f'{label}: reviewed taxonomy {field} differs from canonical mapping'
        if route.get('severity') != expected['severity']:
            yield f'{label}: reviewed taxonomy severity must be {expected["severity"]}'
