"""Regression checks for failure modes seen in the production reviews, not creative scores."""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import review_gate as gate

class ReadinessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'project'; self.root.mkdir()
        (self.root / 'script.txt').write_text('A story with a goal, obstacle and result.')
        (self.root / 'mix.txt').write_text('A separately reviewed mix.')
        self.record = {'schema_version': 1, 'project_id': 'unseen-topic', 'candidate': 'v1',
                       'checks': {}, 'feedback': [], 'rule_trials': []}
        for name in gate.GATES['handover']:
            file = 'mix.txt' if name == 'mix' else 'script.txt'
            self.record['checks'][name] = {'status': 'pass', 'reviewer': 'Recorded reviewer',
                'reviewer_type': 'human' if name in gate.HUMAN else 'tool',
                'evidence': 'Controlled test fixture; not a real film approval.',
                'subjects': [{'path': file, 'sha256': gate.digest(self.root / file)}]}
    def test_explicit_current_reviews_pass(self):
        self.assertTrue(gate.evaluate(self.root, self.record, 'handover')['ready'])
    def test_technical_pass_does_not_replace_listener(self):
        self.record['checks']['story_comprehension'] = {'status': 'pending'}
        self.assertFalse(gate.evaluate(self.root, self.record, 'preview')['ready'])
    def test_agent_cannot_fill_human_acceptance(self):
        self.record['checks']['story_comprehension']['reviewer_type'] = 'agent'
        self.assertFalse(gate.evaluate(self.root, self.record, 'story')['ready'])
    def test_changed_artifact_makes_its_reviews_stale(self):
        (self.root / 'script.txt').write_text('A substantially changed story.')
        report = gate.evaluate(self.root, self.record, 'story')
        self.assertFalse(report['ready'])
        self.assertTrue(any('review_stale:script.txt' in r['reasons'] for r in report['checks']))
    def test_mix_change_preserves_story_approval(self):
        (self.root / 'mix.txt').write_text('Revised sound.')
        self.assertTrue(gate.evaluate(self.root, self.record, 'story')['ready'])
        self.assertFalse(gate.evaluate(self.root, self.record, 'preview')['ready'])
    def test_open_major_feedback_survives_green_checks(self):
        self.record['feedback'] = [{'id': 'F1', 'status': 'retest_pending',
            'blocking_gates': ['preview', 'handover'], 'observation': 'Viewer could not follow.'}]
        self.assertFalse(gate.evaluate(self.root, self.record, 'handover')['ready'])
    def test_artifacts_cannot_depend_on_outside_project(self):
        outside = self.root.parent / 'outside.txt'; outside.write_text('Local-only dependency')
        self.record['checks']['facts']['subjects'] = [{'path': '../outside.txt', 'sha256': gate.digest(outside)}]
        self.assertFalse(gate.evaluate(self.root, self.record, 'story')['ready'])
    def test_resolved_word_is_not_retest_evidence(self):
        self.record['feedback'] = [{'id': 'F1', 'status': 'resolved',
            'blocking_gates': ['story'], 'observation': 'Viewer could not follow.'}]
        self.assertFalse(gate.evaluate(self.root, self.record, 'story')['ready'])
        self.record['feedback'][0]['resolution'] = {'check_ids': ['story_comprehension'],
            'evidence': 'Fixture retelling was reviewed; this is not a film approval.'}
        self.assertTrue(gate.evaluate(self.root, self.record, 'story')['ready'])
    def test_no_result_inference_for_missing_tests(self):
        del self.record['checks']['fresh_context']
        self.assertFalse(gate.evaluate(self.root, self.record, 'handover')['ready'])
    def test_fresh_folder_cli_without_parent_context(self):
        pack = Path(__file__).resolve().parent.parent
        copied = self.root.parent / 'clean-pack'; shutil.copytree(pack, copied, ignore=shutil.ignore_patterns('__pycache__'))
        (self.root / 'review-record.json').write_text(json.dumps(self.record))
        run = subprocess.run([sys.executable, str(copied / 'scripts/review_gate.py'), 'check',
                              str(self.root), '--gate', 'handover'], cwd=self.root.parent,
                              text=True, capture_output=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertTrue(json.loads(run.stdout)['ready'])
    def test_init_does_not_overwrite_existing_decisions(self):
        script = Path(gate.__file__).resolve()
        cmd = [sys.executable, str(script), 'init', str(self.root), '--candidate', 'v1']
        self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
        before = (self.root / 'review-record.json').read_bytes()
        self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 2)
        self.assertEqual(before, (self.root / 'review-record.json').read_bytes())

if __name__ == '__main__': unittest.main()
