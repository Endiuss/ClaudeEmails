"""Estimates gate: fixed scales, every process once, median of independent runs. No model calls."""
import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

from pipeline import config
from pipeline import estimates as est
from pipeline.schemas import estimates_errors
from tests.helpers import make_message, messages_by_id

ROOT = Path(__file__).resolve().parents[1]


def _item(pid, minutes=20, share=0.5, rationale="r"):
    return {"process_id": pid, "minutes": minutes, "automation_share": share, "steps": ["read", "re-key"],
            "rationale": rationale}


def _process(pid, description="d"):
    return {"process_id": pid, "name": pid.title(), "description": description, "automation_idea": "i",
            "metrics": {"occurrences": 2, "monthly_rate": "1.0000", "messages": 3},
            "signals": {"stall": 1, "instance": 2},
            "evidence": [{"message_id": "u/1", "quote": "We still have not received the confirmation.", "signal": "stall"},
                         {"message_id": "u/2", "quote": "Please re-enter the volume for the meter.", "signal": "instance"}]}


MESSAGES = messages_by_id(make_message("u/1", "We still have not received the confirmation.", message_id=""),
                          make_message("u/2", "Please re-enter the volume for the meter.", subject="Vol", message_id=""))


class EstimateSchemaTest(unittest.TestCase):
    def test_valid_answer_passes(self):
        self.assertEqual(estimates_errors({"estimates": [_item("a"), _item("b", 45, 0.2)]}, ["a", "b"]), [])

    def test_values_off_the_scale_are_rejected(self):
        for minutes, share in ((25, 0.5), (20, 0.65), ("20", 0.5), (True, 0.5), (20, 0.9)):
            errors = estimates_errors({"estimates": [_item("a", minutes, share)]}, ["a"])
            self.assertTrue(errors, (minutes, share))

    def test_every_process_exactly_once(self):
        errors = estimates_errors({"estimates": [_item("a"), _item("a"), _item("zzz")]}, ["a", "b"])
        self.assertEqual(errors, ["estimates[1]: a estimated twice", "estimates[2]: unknown process_id 'zzz'",
                                  "b: missing estimate"])

    def test_steps_and_rationale_are_required(self):
        bad = {**_item("a"), "steps": [], "rationale": ""}
        self.assertEqual(len(estimates_errors({"estimates": [bad]}, ["a"])), 2)


class CombineTest(unittest.TestCase):
    def test_median_range_and_matching_rationale(self):
        answers = [{"a": _item("a", 15, 0.4, "one")}, {"a": _item("a", 30, 0.5, "two")},
                   {"a": _item("a", 20, 0.4, "three")}]
        a = est.combine(answers)["a"]
        self.assertEqual((a["minutes_per_occurrence"], a["automation_share"]), (20, 0.4))
        self.assertEqual(a["estimate"]["minutes_values"], [15, 30, 20])
        self.assertEqual((a["estimate"]["minutes_range"], a["estimate"]["share_range"]), ([15, 30], [0.4, 0.5]))
        self.assertEqual(a["estimate_rationale"], "three")

    def test_rationale_falls_back_to_the_median_minutes(self):
        answers = [{"a": _item("a", 20, 0.3, "one")}, {"a": _item("a", 10, 0.5, "two")},
                   {"a": _item("a", 30, 0.4, "three")}]
        a = est.combine(answers)["a"]
        self.assertEqual((a["minutes_per_occurrence"], a["automation_share"], a["estimate_rationale"]), (20, 0.4, "one"))

    def test_one_outlier_does_not_move_the_median(self):
        answers = [{"a": _item("a", 20)}, {"a": _item("a", 20)}, {"a": _item("a", 120)}]
        self.assertEqual(est.combine(answers)["a"]["minutes_per_occurrence"], 20)


class StatusFlowTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.work = Path(self.tmp.name)
        self.processes = [_process("noms"), _process("deals")]
        patcher = mock.patch.object(est, "current_processes", side_effect=lambda w, m: self.processes)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(self.tmp.cleanup)

    def _answer(self, run, minutes=20, share=0.5, pids=("deals", "noms")):
        path = self.work / "estimates" / f"run-{run}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"estimates": [_item(p, minutes, share) for p in pids]}), encoding="utf-8")

    def test_pending_then_done_then_combined(self):
        status = est.estimates_status(self.work, MESSAGES)
        self.assertEqual(status["state"], "pending")
        self.assertEqual([r["run"] for r in status["pending"]], list(range(1, config.ESTIMATE_RUNS + 1)))
        self.assertIn(str((self.work / est.INPUT_FILE).resolve()), status["pending"][0]["prompt"])
        text = (self.work / est.INPUT_FILE).read_text(encoding="utf-8")
        self.assertIn("minutes: one of 5, 10, 15", text)
        self.assertIn("1.5 messages per thread", text)
        for run, minutes in zip((1, 2, 3), (15, 20, 45)):
            self._answer(run, minutes)
        self.assertEqual(est.estimates_status(self.work, MESSAGES), {"state": "done", "runs": 3})
        combined = est.combined_estimates(self.work, self.processes, MESSAGES)
        self.assertEqual(combined["noms"]["minutes_per_occurrence"], 20)

    def test_only_the_failing_run_is_sent_back(self):
        for run in (1, 2, 3):
            self._answer(run)
        self._answer(2, minutes=25)
        status = est.estimates_status(self.work, MESSAGES)
        self.assertEqual([r["run"] for r in status["pending"]], [2])
        self.assertIn("minutes must be one of", status["pending"][0]["prompt"])

    def test_answers_for_other_processes_are_stale(self):
        for run in (1, 2, 3):
            self._answer(run)
        self.assertEqual(est.estimates_status(self.work, MESSAGES)["state"], "done")
        self.processes = [_process("noms", description="changed"), _process("deals")]
        self.assertEqual(len(est.estimates_status(self.work, MESSAGES)["pending"]), 3)
        with self.assertRaises(est.EstimatesNotReady):
            est.combined_estimates(self.work, self.processes, MESSAGES)

    def test_runs_that_keep_failing_stop_the_stage(self):
        for attempt in range(config.MAX_ESTIMATE_ATTEMPTS):
            self._answer(1, minutes=7 + attempt)
            est.estimates_status(self.work, MESSAGES)
        self.assertEqual(est.estimates_status(self.work, MESSAGES)["state"], "failed")


class EstimateHookTest(unittest.TestCase):
    def test_bad_estimate_file_is_sent_back_to_its_writer(self):
        spec = importlib.util.spec_from_file_location("check_output_est", ROOT / ".claude" / "hooks" / "check_output.py")
        hook = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(hook)
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            target = work / "estimates" / "run-2.json"
            target.parent.mkdir()
            target.write_text(json.dumps({"estimates": [_item("noms", minutes=25)]}), encoding="utf-8")
            err = io.StringIO()
            with mock.patch.object(config, "WORK_DIR", work), \
                    mock.patch.object(hook, "load_messages", return_value=MESSAGES), \
                    mock.patch.object(est, "current_processes", return_value=[_process("noms")]), \
                    mock.patch("sys.stdin", io.StringIO(json.dumps({"tool_input": {"file_path": str(target)}}))), \
                    redirect_stderr(err):
                code = hook.main()
        self.assertEqual(code, 2)
        self.assertIn("Estimate run 2, attempt 2", err.getvalue())


if __name__ == "__main__":
    unittest.main()
