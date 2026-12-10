"""Consolidation consensus: several independent runs, code keeps the most central one. No model calls."""
import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

from pipeline import config
from pipeline.consolidation import consensus, consolidation_status, grouping_similarity, process_support
from pipeline.jsonio import read_json, write_json

ROOT = Path(__file__).resolve().parents[1]
WEIGHTS = {"a": 2, "b": 2, "c": 1, "d": 1}


def _proc(pid, labels):
    return {"process_id": pid, "name": pid, "description": "d", "labels": labels, "automation_idea": "i",
            "artifact_type": "sop"}


def _run(*groups, ignored=()):
    return {"processes": [_proc(f"p{i}", list(g)) for i, g in enumerate(groups)], "ignored_labels": list(ignored)}


class SimilarityTest(unittest.TestCase):
    def test_identical_groupings_agree_fully(self):
        run = _run(["a", "b"], ["c", "d"])
        self.assertEqual(grouping_similarity(run, run, WEIGHTS), 1.0)

    def test_no_shared_pairs_agree_not_at_all(self):
        self.assertEqual(grouping_similarity(_run(["a", "b"]), _run(["a"], ["b"]), WEIGHTS), 0.0)

    def test_partial_agreement_is_weighted_by_observations(self):
        # together in A: a-b (4), c-d (1); in B: a-b (4), a-c (2), b-c (2). Shared 4 of union 9.
        self.assertAlmostEqual(grouping_similarity(_run(["a", "b"], ["c", "d"]), _run(["a", "b", "c"], ["d"]), WEIGHTS),
                               4 / 9)

    def test_ignored_labels_are_not_a_group(self):
        self.assertEqual(grouping_similarity(_run(["a"], ignored=["b", "c"]), _run(["a"], ignored=["b", "c"]), WEIGHTS),
                         1.0)


class SupportTest(unittest.TestCase):
    def test_process_reproduced_elsewhere_has_full_support(self):
        self.assertEqual(process_support(["a", "b"], [_run(["a", "b"]), _run(["b", "a"], ["c"])], WEIGHTS), 1.0)

    def test_process_split_elsewhere_has_partial_support(self):
        self.assertEqual(process_support(["a", "b"], [_run(["a"], ["b"])], WEIGHTS), 0.5)


class ConsensusTest(unittest.TestCase):
    def test_keeps_the_most_central_run_and_scores_its_processes(self):
        # agreement: 1-2 = 4/5, 1-3 = 4/9, 2-3 = 4/8, so run 2 is closest to the others
        runs = {1: _run(["a", "b"], ["c", "d"]), 2: _run(["a", "b"], ["c"], ["d"]), 3: _run(["a", "b", "c"], ["d"])}
        result = consensus(runs, WEIGHTS)
        self.assertEqual(result["consensus"]["chosen_run"], 2)
        support = {p["process_id"]: p["support"] for p in result["processes"]}
        self.assertEqual(support["p0"], 0.9)  # whole in run 1 (1.0); inside a larger group in run 3 (0.8)
        self.assertEqual(set(result["consensus"]["agreement"]), {"1-2", "1-3", "2-3"})

    def test_tie_goes_to_the_lowest_run(self):
        runs = {1: _run(["a", "b"]), 2: _run(["a", "b"]), 3: _run(["a", "b"])}
        self.assertEqual(consensus(runs, WEIGHTS)["consensus"]["chosen_run"], 1)


class ConsolidationFlowTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.work = Path(self.tmp.name)
        write_json(self.work / "batches" / "manifest.json", {"batch_ids": ["b1"]})
        accepted = [{"label": k, "label_key": k, "signal": "instance", "message_id": f"u/{k}", "quote": "q q q q q"}
                    for k in ("nomination change", "confirmation chase")]
        write_json(self.work / "validated" / "b1.json", {"accepted": accepted, "attempts": 1})

    def _answer(self, run, groups):
        write_json(self.work / "consolidation" / f"run-{run}.json", _run(*groups))

    def test_pending_runs_then_consensus_file(self):
        first = consolidation_status(self.work)
        self.assertEqual(first["state"], "pending")
        self.assertEqual([p["run"] for p in first["pending"]], list(range(1, config.CONSOLIDATION_RUNS + 1)))
        self.assertIn("consolidation_input", first["pending"][0]["prompt"])
        self.assertIn(str((self.work / "consolidation" / "run-2.json").resolve()), first["pending"][1]["prompt"])
        self._answer(1, [["nomination change", "confirmation chase"]])
        self._answer(2, [["nomination change"], ["confirmation chase"]])
        self._answer(3, [["nomination change", "confirmation chase"]])
        done = consolidation_status(self.work)
        self.assertEqual((done["state"], done["chosen_run"]), ("done", 1))
        written = read_json(self.work / "consolidation.json")
        self.assertEqual(written["processes"][0]["support"], 0.75)  # split in run 2, whole in run 3
        self.assertEqual(written["consensus"]["runs_used"], [1, 2, 3])

    def test_only_the_failing_run_is_sent_back(self):
        self._answer(1, [["nomination change", "confirmation chase"]])
        self._answer(2, [["nope"]])
        self._answer(3, [["nomination change", "confirmation chase"]])
        status = consolidation_status(self.work)
        self.assertEqual([p["run"] for p in status["pending"]], [2])
        self.assertIn("does not exist", status["pending"][0]["prompt"])

    def test_a_run_that_keeps_failing_is_dropped_if_enough_others_pass(self):
        self._answer(1, [["nomination change", "confirmation chase"]])
        self._answer(3, [["nomination change", "confirmation chase"]])
        for attempt in range(config.MAX_CONSOLIDATION_ATTEMPTS):
            self._answer(2, [[f"nope {attempt}"]])
            consolidation_status(self.work)
        status = consolidation_status(self.work)
        self.assertEqual(status["state"], "done")
        self.assertEqual(read_json(self.work / "consolidation.json")["consensus"]["runs_used"], [1, 3])

    def test_too_few_passing_runs_fail_the_stage(self):
        self._answer(1, [["nomination change", "confirmation chase"]])
        for attempt in range(config.MAX_CONSOLIDATION_ATTEMPTS):
            for run in (2, 3):
                self._answer(run, [[f"nope {attempt}"]])
            consolidation_status(self.work)
        self.assertEqual(consolidation_status(self.work)["state"], "failed")

    def test_new_inventory_makes_earlier_runs_stale(self):
        for run in (1, 2, 3):
            self._answer(run, [["nomination change", "confirmation chase"]])
        self.assertEqual(consolidation_status(self.work)["state"], "done")
        accepted = [{"label": "deal fix", "label_key": "deal fix", "signal": "rework", "message_id": "u/9",
                     "quote": "q q q q q"}]
        write_json(self.work / "validated" / "b2.json", {"accepted": accepted, "attempts": 1})
        write_json(self.work / "batches" / "manifest.json", {"batch_ids": ["b1", "b2"]})
        self.assertEqual(len(consolidation_status(self.work)["pending"]), 3)


class ConsolidationHookTest(unittest.TestCase):
    def test_bad_run_file_is_sent_back_to_its_writer(self):
        spec = importlib.util.spec_from_file_location("check_output_cons", ROOT / ".claude" / "hooks" / "check_output.py")
        hook = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(hook)
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            accepted = [{"label": "noms", "label_key": "noms", "signal": "instance", "message_id": "u/1",
                         "quote": "q q q q q"}]
            write_json(work / "batches" / "manifest.json", {"batch_ids": ["b1"]})
            write_json(work / "validated" / "b1.json", {"accepted": accepted, "attempts": 1})
            target = work / "consolidation" / "run-3.json"
            write_json(target, _run(["made up"]))
            err = io.StringIO()
            with mock.patch.object(config, "WORK_DIR", work), \
                    mock.patch("sys.stdin", io.StringIO(json.dumps({"tool_input": {"file_path": str(target)}}))), \
                    redirect_stderr(err):
                code = hook.main()
        self.assertEqual(code, 2)
        self.assertIn("Consolidation run 3, attempt 2", err.getvalue())


if __name__ == "__main__":
    unittest.main()
