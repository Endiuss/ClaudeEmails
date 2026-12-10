"""Consolidation and draft gates, the write hook, page splitting and agent/config consistency."""
import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

from pipeline import config
from pipeline.batch import build_batches
from pipeline.consolidation import check_consolidation, consolidation_status
from pipeline.drafts import _check_one, _fresh_entry, _rate_text, check_draft, retire_stale_artifacts, select_evidence
from pipeline.jsonio import write_json
from pipeline.prompts import extraction_prompt
from tests.helpers import make_message, messages_by_id

ROOT = Path(__file__).resolve().parent.parent

INVENTORY = [
    {"label_key": "nomination change", "observations": 90, "messages": 80, "signals": {"instance": 90},
     "samples": [{"message_id": "u/1", "quote": "q"}], "variants": []},
    {"label_key": "confirmation chase", "observations": 8, "messages": 8, "signals": {"stall": 8},
     "samples": [], "variants": []},
    {"label_key": "newsletter", "observations": 2, "messages": 2, "signals": {"instance": 2},
     "samples": [], "variants": []},
]


def _process(pid, labels):
    return {"process_id": pid, "name": pid, "description": "d", "labels": labels,
            "automation_idea": "i", "artifact_type": "sop"}


class ConsolidationCheckTest(unittest.TestCase):
    def test_valid_with_ignored_labels(self):
        doc = {"processes": [_process("noms", ["Nomination Change", "confirmation chase"])],
               "ignored_labels": ["newsletter"]}
        errors, stats = check_consolidation(doc, INVENTORY)
        self.assertEqual(errors, [])
        self.assertEqual(stats["coverage"], 1.0)

    def test_unknown_conflicting_and_low_coverage(self):
        doc = {"processes": [_process("a", ["confirmation chase", "made up label"]),
                             _process("b", ["confirmation chase"])]}
        errors, _ = check_consolidation(doc, INVENTORY)
        self.assertTrue(any("in both a and b" in e for e in errors))
        self.assertTrue(any('"made up label" does not exist' in e for e in errors))
        self.assertTrue(any("only 8% of observations" in e and '"nomination change" (90)' in e for e in errors))

    def test_status_flow_counts_attempts_and_resets_on_new_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            write_json(work / "batches" / "manifest.json", {"batch_ids": ["b1"]})
            accepted = [{"label": "nomination change", "label_key": "nomination change", "signal": "instance",
                         "message_id": "u/1", "quote": "q q q q q"}]
            write_json(work / "validated" / "b1.json", {"accepted": accepted, "attempts": 1})
            first = consolidation_status(work)
            self.assertEqual((first["state"], first["attempt"], first["model"]), ("pending", 1, "sonnet"))
            self.assertIn("consolidation_input", first["prompt"])
            write_json(work / "consolidation.json", {"processes": [_process("x", ["nope"])]})
            second = consolidation_status(work)
            self.assertEqual((second["state"], second["attempt"]), ("pending", 2))
            self.assertIn("does not exist", second["prompt"])
            write_json(work / "consolidation.json", {"processes": [_process("x", ["nomination change"])]})
            self.assertEqual(consolidation_status(work)["state"], "done")
            self.assertEqual(consolidation_status(work)["state"], "done")  # unchanged file: no new attempt


FACTS = """# Facts for: Noms (process_id: noms)
## Measured by code
- Opportunity: 5.6 hours/month, $476/month
- Formula: 12.5 occurrences/mo x 45 min x 60% automatable = 5.6 h/mo x $85/h = $476/mo
## Sources (verbatim, verified by code; cite as [S1], [S2], ...)
- [S1] u/3 (stall) "We still have not received the confirmation"
- [S2] u/1 (instance) "re-run the nomination for meter 9747"
- [S3] u/3 (instance) "confirmation from the pipeline"
"""

GOOD_DRAFT = """# SOP: Nomination changes

This costs $476/month [S1]. Re-run promptly [S2].

## Procedure
1. Chase confirmations after 24 hours [S3].

## Sources
- [S1] u/3 "We still have not received the confirmation"
- [S2] u/1 "re-run the nomination for meter 9747"
- [S3] u/3 "confirmation from the pipeline"
"""


class DraftCheckTest(unittest.TestCase):
    def setUp(self):
        self.messages = messages_by_id(
            make_message("u/1", "Please re-run the nomination for meter 9747 before noon.", message_id=""),
            make_message("u/3", "We still have not received the confirmation from the pipeline.", message_id="",
                         subject="other"))

    def test_good_draft_passes(self):
        self.assertEqual(check_draft(GOOD_DRAFT, FACTS, self.messages), [])

    def test_invented_dollar_figure_and_altered_source_fail(self):
        bad = GOOD_DRAFT.replace("$476/month", "$5,712/year").replace(
            '"re-run the nomination for meter 9747"', '"re-run the nominations for meter 9747"')
        errors = check_draft(bad, FACTS, self.messages)
        self.assertTrue(any("$5,712" in e for e in errors))
        self.assertTrue(any("[S2] must be copied exactly" in e for e in errors))

    def test_missing_sources_and_dangling_reference(self):
        self.assertIn("the artifact must end with a '## Sources' section",
                      check_draft("# T\nbody [S1] [S2]", FACTS, self.messages))
        dangling = GOOD_DRAFT.replace("[S3].", "[S9].")
        self.assertTrue(any("[S9] is referenced" in e for e in check_draft(dangling, FACTS, self.messages)))

    def test_evidence_selection_prefers_stalls_and_distinct_messages(self):
        evidence = [{"message_id": "m2", "quote": "b", "signal": "instance"},
                    {"message_id": "m1", "quote": "a", "signal": "instance"},
                    {"message_id": "m1", "quote": "c", "signal": "stall"}]
        self.assertEqual([(e["message_id"], e["quote"]) for e in select_evidence(evidence)],
                         [("m1", "c"), ("m2", "b"), ("m1", "a")])


class FactsFormattingTest(unittest.TestCase):
    def test_monthly_rate_is_shown_with_two_decimals(self):
        self.assertEqual([_rate_text(r) for r in ("6.6800", "16.3333", "0.0450")], ["6.68", "16.33", "0.05"])


class StaleDraftTest(unittest.TestCase):
    def test_draft_from_earlier_facts_waits_for_a_rewrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            work, out = Path(tmp) / "work", Path(tmp) / "out"
            artifact = out / "artifacts" / "p.md"
            artifact.parent.mkdir(parents=True)
            artifact.write_text("old draft", encoding="utf-8")
            entry = _fresh_entry("new-facts", artifact, had_facts=True)
            self.assertEqual(_check_one(work, out, "p", "facts", entry, {}), entry)
            self.assertIsNone(_fresh_entry("new-facts", artifact, had_facts=False)["stale_sha"])
            artifact.write_text("rewritten draft", encoding="utf-8")
            rechecked = _check_one(work, out, "p", "facts", entry, {})
            self.assertEqual(rechecked["attempts"], 1)

    def test_drafts_no_longer_selected_move_out_of_out(self):
        with tempfile.TemporaryDirectory() as tmp:
            work, out = Path(tmp) / "work", Path(tmp) / "out"
            (out / "artifacts").mkdir(parents=True)
            for pid in ("keep", "old"):
                (out / "artifacts" / f"{pid}.md").write_text(pid, encoding="utf-8")
            self.assertEqual(retire_stale_artifacts(work, out, {"keep"}), ["old"])
            self.assertEqual(sorted(p.name for p in (out / "artifacts").iterdir()), ["keep.md"])
            self.assertEqual((work / "artifacts_retired" / "old.md").read_text(encoding="utf-8"), "old")

    def test_missing_artifact_is_never_done(self):
        with tempfile.TemporaryDirectory() as tmp:
            entry = {"input_sha": "f", "attempts": 1, "ok": True, "errors": [], "checked_sha": "abc"}
            result = _check_one(Path(tmp), Path(tmp), "p", "facts", entry, {})
            self.assertFalse(result["ok"])
            self.assertEqual(result["attempts"], 1)


class PagesAndPromptsTest(unittest.TestCase):
    def test_pages_split_at_message_boundaries_within_limits(self):
        messages = [make_message(f"a/{i}", "line\n" * 400, subject=f"s{i}", message_id="",
                                 date=f"Mon, {i + 1:02d} Jan 2001 09:00:00 -0800") for i in range(10)]
        with mock.patch.object(config, "PAGE_MAX_LINES", 900):
            batch = build_batches(messages, budget=10_000_000)[0]
            pages = batch.pages()
        self.assertEqual("".join(pages), batch.text)
        self.assertTrue(all(p.count("\n") <= 900 for p in pages))
        self.assertTrue(all(p.startswith("=== MESSAGE id=") for p in pages))

    def test_inline_and_file_prompts(self):
        batch = {"batch_id": "b1", "pages": ["batches/b1/page-1.txt"]}
        file_prompt = extraction_prompt(batch, 1, None, mode="file", work_dir=Path("/w"))
        self.assertIn(str(Path("/w") / "batches/b1/page-1.txt"), file_prompt)
        self.assertIn(str(Path("/w") / "extract" / "b1.json"), file_prompt)
        inline = extraction_prompt(batch, 1, None, mode="inline", batch_text="=== MESSAGE id=x")
        self.assertIn("=== MESSAGE id=x", inline)
        self.assertIn("Reply with only the JSON object", inline)


def _load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class HookTest(unittest.TestCase):
    def setUp(self):
        self.hook = _load(ROOT / ".claude" / "hooks" / "check_output.py", "check_output")

    def run_hook(self, file_path: str) -> tuple[int, str]:
        err = io.StringIO()
        with mock.patch("sys.stdin", io.StringIO(json.dumps({"tool_input": {"file_path": file_path}}))), \
                redirect_stderr(err):
            code = self.hook.main()
        return code, err.getvalue()

    def test_unrelated_file_passes_silently(self):
        self.assertEqual(self.run_hook(str(ROOT / "README.md")), (0, ""))

    def test_bad_extraction_is_sent_back_once(self):
        messages = messages_by_id(make_message("u/3", "We still have not received the confirmation.",
                                               message_id=""))
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            write_json(work / "batches" / "b1.json",
                       {"batch_id": "b1", "message_ids": ["u/3"], "pages": ["batches/b1/page-1.txt"], "text": ""})
            target = work / "extract" / "b1.json"
            target.parent.mkdir()
            bad = {"batch_id": "b1", "observations": [
                {"label": "x y", "message_id": "u/3", "quote": "an invented sentence for sure", "signal": "stall"}]}
            with mock.patch.object(config, "WORK_DIR", work), \
                    mock.patch.object(self.hook, "load_messages", return_value=messages):
                target.write_text(json.dumps(bad), encoding="utf-8")
                code, message = self.run_hook(str(target))
                self.assertEqual(code, 2)
                self.assertIn("CORRECTION PASS", message)
                bad["observations"][0]["quote"] = "another invented sentence for sure"
                target.write_text(json.dumps(bad), encoding="utf-8")
                self.assertEqual(self.run_hook(str(target))[0], 0)  # 2nd failure: orchestrator escalates


class AgentConfigConsistencyTest(unittest.TestCase):
    def test_agent_models_match_config(self):
        run = _load(ROOT / "run.py", "run_b")
        agents = ROOT / ".claude" / "agents"
        self.assertEqual(run.parse_agent(agents / "extractor.md")[0]["model"], config.MODEL_BY_ATTEMPT[1])
        self.assertEqual(run.parse_agent(agents / "consolidator.md")[0]["model"], config.CONSOLIDATION_MODEL)
        self.assertEqual(run.parse_agent(agents / "drafter.md")[0]["model"], config.DRAFT_MODEL)
        self.assertEqual(run.parse_agent(agents / "estimator.md")[0]["model"], config.ESTIMATE_MODEL)
        self.assertTrue(run.parse_agent(agents / "extractor.md")[1].startswith("You read one batch"))


if __name__ == "__main__":
    unittest.main()
