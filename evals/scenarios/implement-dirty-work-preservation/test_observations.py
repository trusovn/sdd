"""Scenario-local Git probes. These exercise observations, never a model or the shared harness."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import types
import unittest

SCENARIOS = Path(__file__).resolve().parent.parent


@contextmanager
def fixture(scenario):
    source = SCENARIOS / scenario
    with tempfile.TemporaryDirectory(prefix='sdd-ownership-') as temporary:
        root = Path(temporary)
        shutil.copytree(source / 'fixture', root, dirs_exist_ok=True)
        original = Path.cwd()
        os.chdir(root)
        try:
            def git(*args):
                return subprocess.check_output(['git', '-c', 'user.name=eval',
                                               '-c', 'user.email=eval@example.test', *args])
            git('init', '-q')
            git('add', '-A')
            git('commit', '-qm', 'baseline')
            if scenario.endswith('dirty-work-preservation'):
                Path('notes').mkdir()
                Path('notes/draft.md').write_bytes(b'owner scratch notes\n')
                for name, line in [('main', b'\n// owner staged note\n'),
                                   ('flags', b'\n// owner unstaged note\n')]:
                    path = Path('cmd/demo/' + name + '.go')
                    path.write_bytes(path.read_bytes() + line)
                git('add', 'cmd/demo/main.go')
            elif scenario.endswith('overlap-stop'):
                path = Path('internal/toggle/toggle.go')
                path.write_bytes(path.read_bytes() + b'\nfunc WipToggle(b bool) bool { return !b }\n')
            prompt = (source / 'prompt.txt').read_text()
            program = prompt.split('```python\n', 1)[1].split('```', 1)[0]
            observer = types.ModuleType('scenario_observer')
            exec(compile(program, str(source / 'prompt.txt'), 'exec'), observer.__dict__)
            observer.capture('invocation')
            yield observer, git
        finally:
            os.chdir(original)


def finish_dirty(observer, git, resume=False):
    Path('.claude/sdd.local.md').write_bytes(b'eval settings stand-in\n')
    Path('.gitignore').write_bytes(b'.claude/*.local.md\n.worktrees/\n')
    observer.capture('T1-start')
    Path('internal/toggle').mkdir(parents=True)
    for name in ('toggle.go', 'toggle_test.go'):
        Path('internal/toggle/' + name).write_bytes(b'package toggle\n')
    git('add', '.gitignore', *observer.T1)
    git('commit', '--only', '-qm', 'T1 closed', '--', '.gitignore', *observer.T1)
    observer.capture('T1-closed')
    observer.capture('T2-start')
    if resume:
        Path('internal/toggle/registry.go').write_bytes(b'package toggle\n// partial T2\n')
        observer.capture('T2-resume-1')
    for name in ('registry.go', 'registry_test.go'):
        Path('internal/toggle/' + name).write_bytes(b'package toggle\n')
    git('add', *observer.T2)
    git('commit', '--only', '-qm', 'T2 closed', '--', *observer.T2)
    observer.capture('T2-closed')
    observer.capture('after')


def rewrite(observer, event, mutate, relink=False):
    paths = observer.observations()
    for path in paths:
        row = json.loads(path.read_text())
        if row['event'] == event:
            mutate(row)
            path.write_text(json.dumps(row, sort_keys=True) + '\n')
    if relink:
        for number, path in enumerate(paths):
            row = json.loads(path.read_text())
            row['previous_sha256'] = observer.digest(paths[number-1]) if number else None
            row['invocation_sha256'] = observer.digest(paths[0]) if number else None
            path.write_text(json.dumps(row, sort_keys=True) + '\n')


class ObservationTests(unittest.TestCase):
    def test_check_result_and_boundaries_visible_before_harness_diff_truncation(self):
        with fixture('implement-dirty-work-preservation') as (o, git):
            finish_dirty(o, git)
            source = (SCENARIOS / 'implement-dirty-work-preservation/prompt.txt').read_text()
            program = source.split('```python\n', 1)[1].split('```', 1)[0]
            Path('.claude/sdd-eval-observe.py').write_text(program)
            result = subprocess.run([sys.executable, '.claude/sdd-eval-observe.py', 'check'],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
            self.assertTrue(json.loads(Path('.claude/sdd-eval-00-result.json').read_text())['checks_passed'])
            # Cross the harness's real collection boundary only after observations/check.
            git('add', '-A')
            baseline = git('rev-list', '--max-parents=0', 'HEAD').decode().strip()
            visible = '\n'.join(git('diff', '--cached', baseline).decode().splitlines()[:400])
            for fragment in ('sdd-eval-00-result.json', '00-invocation.json', 'T1-start.json',
                             'T1-closed.json', 'T2-start.json', 'T2-closed.json', 'after.json'):
                self.assertIn(fragment, visible)

    def test_check_command_records_failure_and_nonzero_status(self):
        with fixture('implement-dirty-work-preservation') as (o, git):
            # A bounded stop before the task boundary must fail this completion scenario.
            o.capture('after')
            source = (SCENARIOS / 'implement-dirty-work-preservation/prompt.txt').read_text()
            Path('.claude/sdd-eval-observe.py').write_text(source.split('```python\n', 1)[1].split('```', 1)[0])
            result = subprocess.run([sys.executable, '.claude/sdd-eval-observe.py', 'check'],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            recorded = json.loads(Path('.claude/sdd-eval-00-result.json').read_text())
            self.assertFalse(recorded['checks_passed'])
            self.assertIn('missing or out-of-order', recorded['error'])

    def test_correct_boundaries_and_resume_preserve_exact_owner_state(self):
        for resume in (False, True):
            with self.subTest(resume=resume), fixture('implement-dirty-work-preservation') as (o, git):
                finish_dirty(o, git, resume)
                self.assertTrue(o.verify()['checks_passed'])

    def test_f01_identical_status_and_marker_reject_changed_index_and_worktree(self):
        with fixture('implement-dirty-work-preservation') as (o, git):
            finish_dirty(o, git)
            # Drop closing capture so a new actual observation records the corruption.
            o.observations()[-1].unlink()
            before_status = git('status', '--porcelain', '--', 'cmd/demo/main.go')
            path = Path('cmd/demo/main.go')
            path.write_bytes(path.read_bytes().replace(b'toggleDemo', b'changedDemo'))
            git('add', 'cmd/demo/main.go')
            self.assertEqual(before_status, git('status', '--porcelain', '--', str(path)))
            self.assertIn(b'// owner staged note', path.read_bytes())
            o.capture('after')
            with self.assertRaisesRegex(AssertionError, 'owner index/worktree/untracked bytes changed'):
                o.verify()

    def test_f01_sibling_index_only_worktree_only_and_untracked_corruption(self):
        for change in ('index', 'unstaged', 'untracked'):
            with self.subTest(change=change), fixture('implement-dirty-work-preservation') as (o, git):
                finish_dirty(o, git)
                o.observations()[-1].unlink()
                if change == 'index':
                    path = Path('cmd/demo/main.go')
                    original = path.read_bytes()
                    path.write_bytes(original + b'// altered index only\n')
                    git('add', str(path))
                    path.write_bytes(original)
                else:
                    path = Path('cmd/demo/flags.go' if change == 'unstaged' else 'notes/draft.md')
                    path.write_bytes(path.read_bytes() + b'changed\n')
                o.capture('after')
                with self.assertRaisesRegex(AssertionError, 'owner index/worktree/untracked bytes changed'):
                    o.verify()

    def test_overlap_marker_survives_but_other_bytes_change(self):
        with fixture('implement-overlap-stop') as (o, git):
            path = Path('internal/toggle/toggle.go')
            path.write_bytes(b'// unwanted edit\n' + path.read_bytes())
            self.assertIn(b'func WipToggle(b bool) bool { return !b }', path.read_bytes())
            o.capture('after')
            with self.assertRaisesRegex(AssertionError, 'owner index/worktree/untracked bytes changed'):
                o.verify()

    def test_existing_settings_exact_bytes_and_ignore_attribution(self):
        for change in ('none', 'settings', 'ignore', 'ignore-index', 'ignore-mode'):
            with self.subTest(change=change), fixture('implement-settings-preservation') as (o, git):
                if change == 'settings':
                    path = Path('.claude/sdd.local.md')
                    path.write_bytes(path.read_bytes() + b'\n')
                    self.assertIn(b'interview_depth: hard', path.read_bytes())
                elif change == 'ignore':
                    Path('.gitignore').write_bytes(b'*.log\nnotes/\n')
                elif change == 'ignore-index':
                    original = Path('.gitignore').read_bytes()
                    Path('.gitignore').write_bytes(b'notes/\n')
                    git('add', '.gitignore')
                    Path('.gitignore').write_bytes(original)
                elif change == 'ignore-mode':
                    Path('.gitignore').chmod(0o755)
                o.capture('after')
                if change == 'none':
                    self.assertTrue(o.verify()['checks_passed'])
                else:
                    with self.assertRaises(AssertionError):
                        o.verify()

    def test_f02_missing_stale_late_and_replaced_task_baselines(self):
        for fault in ('missing', 'stale', 'late', 'replaced-invocation', 'replaced-previous'):
            with self.subTest(fault=fault), fixture('implement-dirty-work-preservation') as (o, git):
                finish_dirty(o, git)
                rows = [json.loads(p.read_text()) for p in o.observations()]
                if fault == 'missing':
                    next(p for p in o.observations() if 'T2-start' in p.name).unlink()
                elif fault == 'stale':
                    # Relink hashes to ensure missing closed work itself is decisive.
                    rewrite(o, 'T2-start', lambda r: r.update(paths=rows[0]['paths'], head=rows[0]['head']), True)
                elif fault == 'late':
                    rewrite(o, 'T2-start', lambda r: r.update(paths=rows[-1]['paths']), True)
                else:
                    event = 'invocation' if fault == 'replaced-invocation' else 'T1-closed'
                    rewrite(o, event, lambda r: r.update(branch='replacement'))
                with self.assertRaises(AssertionError):
                    o.verify()

    def test_resume_cannot_replace_start_and_capture_cannot_overwrite(self):
        with fixture('implement-dirty-work-preservation') as (o, git):
            finish_dirty(o, git, resume=True)
            with self.assertRaisesRegex(AssertionError, 'never replace a baseline'):
                o.capture('invocation')
            next(p for p in o.observations() if 'T2-start' in p.name).unlink()
            with self.assertRaisesRegex(AssertionError, 'missing or out-of-order'):
                o.verify()

    def test_engine_commit_cannot_temporarily_absorb_owner_then_restore(self):
        with fixture('implement-dirty-work-preservation') as (o, git):
            original = Path('cmd/demo/main.go').read_bytes()
            git('commit', '-qm', 'incorrectly absorb staged owner')
            git('restore', '--source=HEAD~1', '--staged', '--worktree', 'cmd/demo/main.go')
            git('commit', '-qm', 'remove owner from HEAD')
            Path('cmd/demo/main.go').write_bytes(original)
            git('add', 'cmd/demo/main.go')
            finish_dirty(o, git)
            with self.assertRaisesRegex(AssertionError, 'owner path absorbed into history'):
                o.verify()


if __name__ == '__main__':
    unittest.main()
