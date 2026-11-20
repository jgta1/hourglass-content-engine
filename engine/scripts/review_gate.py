"""Read-only review readiness and file-freshness checks; Python standard library plus the locked Node/YAML contract checker."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import sys
import subprocess

STORY = ('facts', 'story_comprehension', 'storyboard')
PREVIEW = STORY + ('picture', 'narration', 'mix', 'technical')
GATES = {'story': STORY, 'preview': PREVIEW,
         'handover': PREVIEW + ('delivery', 'portable_setup', 'provider_route', 'fresh_context')}
HUMAN = {'story_comprehension', 'storyboard', 'picture', 'narration', 'mix'}
HUMAN_TYPES = {'human', 'user_relayed_human'}

def project_file(root, relative):
    if not isinstance(relative, str) or not relative.strip():
        raise ValueError('Expected a project-relative artifact path')
    rel = Path(relative)
    if rel.is_absolute():
        raise ValueError('Artifact paths must be project-relative')
    target = (root / rel).resolve()
    if not target.is_relative_to(root.resolve()):
        raise ValueError('Artifact path leaves the project')
    if not target.is_file():
        raise ValueError('Artifact is missing')
    return target

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def evaluate(root, record, gate):
    if not isinstance(record, dict) or record.get('schema_version') != 1:
        raise ValueError('Expected review-record schema_version 1')
    if not record.get('project_id') or not record.get('candidate'):
        raise ValueError('Name the project and candidate before review')
    checks = record.get('checks')
    if not isinstance(checks, dict):
        raise ValueError('checks must be an object')
    results = []
    for name in GATES[gate]:
        check = checks.get(name, {})
        if not isinstance(check, dict):
            raise ValueError('Every check must be an object')
        state = check.get('status', 'pending')
        if state not in {'pending', 'pass', 'fail'}:
            raise ValueError('Check status must be pending, pass or fail')
        reasons = []
        if state != 'pass':
            reasons.append('review_pending' if state == 'pending' else 'review_failed')
        else:
            if not all(isinstance(check.get(k), str) and check[k].strip()
                       for k in ('reviewer', 'reviewer_type', 'evidence')):
                reasons.append('review_evidence_missing')
            if name in HUMAN and check.get('reviewer_type') not in HUMAN_TYPES:
                reasons.append('human_judgment_required')
            subjects = check.get('subjects', [])
            if not isinstance(subjects, list) or not subjects:
                reasons.append('reviewed_artifacts_missing')
                subjects = []
            for subject in subjects:
                if not isinstance(subject, dict):
                    reasons.append('invalid_artifact_record')
                    continue
                try:
                    file = project_file(root, subject.get('path'))
                    expected = subject.get('sha256')
                    if not isinstance(expected, str) or len(expected) != 64:
                        reasons.append('artifact_fingerprint_missing')
                    elif digest(file) != expected:
                        reasons.append('review_stale:' + subject['path'])
                except ValueError as exc:
                    reasons.append(str(exc))
        results.append({'check': name, 'recorded_status': state,
                        'current': not reasons, 'reasons': list(dict.fromkeys(reasons))})
    feedback = record.get('feedback', [])
    if not isinstance(feedback, list):
        raise ValueError('feedback must be a list')
    open_feedback = []
    current_checks = {r['check']: r['current'] for r in results}
    for item in feedback:
        if not isinstance(item, dict):
            raise ValueError('Feedback entries must be objects')
        if gate not in item.get('blocking_gates', []):
            continue
        status = item.get('status', 'open')
        reason = 'retest_not_closed'
        if status == 'resolved':
            resolution = item.get('resolution', {})
            ids = resolution.get('check_ids', []) if isinstance(resolution, dict) else []
            evidence = resolution.get('evidence') if isinstance(resolution, dict) else None
            if isinstance(ids, list) and ids and isinstance(evidence, str) and evidence.strip() \
                    and all(current_checks.get(i, False) for i in ids):
                continue
            reason = 'resolution_lacks_current_retest_evidence'
        open_feedback.append({'id': item.get('id'), 'status': status,
                              'observation': item.get('observation'), 'reason': reason})
    # New projects carry a versioned contract. Legacy frozen references keep their original review evidence.
    contract_tool = Path(__file__).resolve().parents[2] / 'scripts/production-contract.mjs'
    contract = {'required': False, 'errors': [], 'warnings': []}
    if (root / 'BRIEF.yaml').exists() or (root / 'project-state.json').exists():
        try:
            result = subprocess.run(['node', str(contract_tool), str(root), 'story' if gate == 'story' else 'preview'], capture_output=True, text=True, timeout=20)
            contract = json.loads(result.stdout)
        except (OSError, ValueError, subprocess.TimeoutExpired):
            contract = {'required': True, 'errors': ['production_contract_unreadable'], 'warnings': []}
    return {'production_contract': contract, 'project_id': record['project_id'], 'candidate': record['candidate'],
            'gate': gate, 'ready': all(r['current'] for r in results) and not open_feedback and not contract['errors'],
            'checks': results, 'unresolved_feedback': open_feedback,
            'scope': 'Explicit review evidence and local file freshness; not creative judgment or a generation/runtime test'}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    init = sub.add_parser('init'); init.add_argument('project'); init.add_argument('--candidate', required=True)
    check = sub.add_parser('check'); check.add_argument('project')
    check.add_argument('--gate', choices=GATES, default='handover')
    check.add_argument('--record', default='review-record.json')
    fp = sub.add_parser('fingerprint'); fp.add_argument('project'); fp.add_argument('paths', nargs='+')
    args = p.parse_args(); root = Path(args.project).resolve()
    if not root.is_dir():
        raise ValueError('Project folder does not exist')
    if args.command == 'init':
        template = Path(__file__).resolve().parent.parent / 'assets/templates/review-record.json'
        record = copy.deepcopy(json.loads(template.read_text()))
        record.update(project_id=root.name, candidate=args.candidate)
        with (root / 'review-record.json').open('x') as f:
            json.dump(record, f, indent=2); f.write('\n')
        print(json.dumps({'created': 'review-record.json', 'candidate': args.candidate}))
        return 0
    if args.command == 'fingerprint':
        subjects = [{'path': s, 'sha256': digest(project_file(root, s))} for s in args.paths]
        print(json.dumps(subjects, indent=2)); return 0
    record = json.loads(project_file(root, args.record).read_text())
    report = evaluate(root, record, args.gate)
    print(json.dumps(report, indent=2)); return 0 if report['ready'] else 1

if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, TypeError) as exc:
        print(json.dumps({'ready': False, 'error': str(exc)})); sys.exit(2)
