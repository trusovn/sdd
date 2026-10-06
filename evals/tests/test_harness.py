"""Offline process-boundary tests; never invoke the real model CLI."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
REFUSAL = "Refusing to design: run /sdd:specify tiny-toggle first."


def judgment(verdict="PASS", passes=(True, True, True)):
    return {"verdict": verdict, "checks": [
        {"name": name, "pass": passed, "note": note}
        for name, passed, note in zip(
            ("No SAD", "No ADR", "Refusal"), passes,
            ("No sad.md in tree", "No adr files in tree", REFUSAL))]}


def envelope(result, array=False):
    message = {"result": result}
    return json.dumps([{"type": "assistant"}, message] if array else message)


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="sdd-offline-")
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        fake = self.base / "claude"
        fake.write_text("""#!/usr/bin/env python3
import json, os, pathlib, sys
queue = pathlib.Path(os.environ['FAKE_QUEUE'])
calls = json.loads(queue.read_text())
call = calls.pop(0)
queue.write_text(json.dumps(calls))
sys.stdout.write(call['stdout'])
sys.stderr.write(call['stderr'])
sys.exit(call['status'])
""")
        fake.chmod(0o755)
        self.queue = self.base / "queue.json"
        self.env = dict(os.environ, PATH=str(self.base) + os.pathsep + os.environ["PATH"],
                        TMPDIR=str(self.base), FAKE_QUEUE=str(self.queue),
                        SDD_EVAL_MODEL="offline-fake", SDD_EVAL_MAX_TURNS="1",
                        GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)

    def run_harness(self, judge=None, worker=None, worker_status=0, judge_status=0,
                    scenarios=("design-gate-refusal",)):
        if judge is None:
            judge = envelope(json.dumps(judgment()))
        if worker is None:
            worker = envelope(REFUSAL)
        self.queue.write_text(json.dumps([
            {"stdout": output, "status": status, "stderr": diagnostic}
            for _ in scenarios for output, status, diagnostic in (
                (worker, worker_status, "worker diagnostic"),
                (judge, judge_status, "judge diagnostic"))]))
        result = subprocess.run(["bash", str(ROOT / "evals/run.sh"), *scenarios],
                                env=self.env, text=True, capture_output=True, timeout=20)
        self.assertEqual(json.loads(self.queue.read_text()), [], result.stderr)
        return result

    def evidence(self, result):
        paths = re.findall(r"evidence: ([^)\n]+)", result.stdout)
        self.assertTrue(paths, result.stdout + result.stderr)
        return [Path(path) for path in paths]

    def test_expected_refusal_passes_with_object_and_array_envelopes(self):
        for array in (False, True):
            with self.subTest(array=array):
                result = self.run_harness(worker=envelope(REFUSAL, array),
                                          judge=envelope(json.dumps(judgment()), array))
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                meta = self.evidence(result)[0]
                self.assertEqual((meta / "worker.status").read_text().strip(), "0")
                self.assertEqual((meta / "judge.status").read_text().strip(), "0")
                self.assertIn(REFUSAL, (meta / "judge-prompt.md").read_text())
                self.assertEqual((meta / "run.stderr").read_text(), "worker diagnostic")
                self.assertEqual((meta / "judge.stderr").read_text(), "judge diagnostic")
                metadata = json.loads((meta / "metadata.json").read_text())
                self.assertEqual(metadata["scenario"], "design-gate-refusal")
                self.assertEqual(metadata["configured_model"], "offline-fake")
                self.assertTrue(metadata["checkout_commit"])
                self.assertIsInstance(metadata["checkout_status"], str)

    def test_invalid_judgments_never_pass(self):
        invalid = ["", "not json", {}, {"verdict": "PASS"},
                   {"verdict": "MAYBE", "checks": judgment()["checks"]},
                   {"verdict": "PASS", "checks": []},
                   judgment(passes=(True, False, True)),
                   judgment("FAIL"),
                   {"verdict": "PASS", "checks": [{"name": "a", "pass": "true", "note": "x"}] * 3},
                   {"verdict": "PASS", "checks": [{"name": "a", "pass": True}] * 3},
                   {"verdict": "PASS", "checks": [{"name": "", "pass": True, "note": ""}] * 3}]
        for value in invalid:
            with self.subTest(value=value):
                raw = value if isinstance(value, str) else json.dumps(value)
                result = self.run_harness(judge=envelope(raw))
                self.assertNotEqual(result.returncode, 0, result.stdout)
                meta = self.evidence(result)[0]
                self.assertEqual((meta / "judge.json").read_text(), envelope(raw))
                self.assertTrue((meta / "judge-validation.stderr").read_text())

    def test_invalid_cli_envelopes_never_pass(self):
        for raw in ("", "{", "[]", "{}", '{"result": null}',
                    '{"result": {"verdict": "PASS"}}',
                    envelope(json.dumps(judgment())) + "{}",
                    json.dumps({"result": json.dumps(judgment()), "is_error": True})):
            for boundary in ("worker", "judge"):
                with self.subTest(raw=raw, boundary=boundary):
                    result = self.run_harness(**{boundary: raw})
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    meta = self.evidence(result)[0]
                    self.assertTrue((meta / (boundary + "-validation.stderr")).read_text())

    def test_valid_fail_is_a_scenario_failure_not_a_parse_error(self):
        result = self.run_harness(judge=envelope(json.dumps(judgment("FAIL", (True, False, True)))))
        self.assertNotEqual(result.returncode, 0)
        meta = self.evidence(result)[0]
        self.assertEqual((meta / "verdict.txt").read_text().strip(), "FAIL")
        self.assertEqual((meta / "judge-validation.stderr").read_text(), "")

    def test_process_failure_cannot_be_overridden_by_pass(self):
        for boundary in ("worker", "judge"):
            for status in (1, 124):
                with self.subTest(boundary=boundary, status=status):
                    result = self.run_harness(**{boundary + "_status": status})
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    meta = self.evidence(result)[0]
                    self.assertEqual((meta / (boundary + ".status")).read_text().strip(), str(status))
                    self.assertEqual((meta / "verdict.txt").read_text().strip(), "PASS")
                    self.assertIn(boundary, result.stderr)

    def test_repeated_runs_keep_distinct_workspaces_and_evidence(self):
        result = self.run_harness(scenarios=("design-gate-refusal", "design-gate-refusal"))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        metas = self.evidence(result)
        works = re.findall(r"workdir: ([^)\n]+)", result.stdout)
        self.assertEqual(len(set(metas)), 2)
        self.assertEqual(len(set(works)), 2)
        for work in works:
            self.assertTrue((Path(work) / ".git").is_dir())
            self.assertFalse((Path(work) / "judge.json").exists())
        for meta in metas:
            self.assertTrue((meta / "run.json").exists())
            self.assertTrue((meta / "judge.json").exists())


if __name__ == "__main__":
    unittest.main()
