import json
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from pipeline import config
from pipeline.aggregate import build_processes, label_inventory
from pipeline.jsonio import write_json
from pipeline.schemas import consolidation_errors
from pipeline.score import rank_opportunities, score_process, totals
from pipeline.validate import OriginIndex, pending_batches, validate_extraction, verify_evidence
from tests.helpers import make_message, messages_by_id

ORIGIN_TEXT = "Please re-run the nomination for meter 9747 before noon today."
REPLY_BODY = "Done.\n\n-----Original Message-----\nFrom: x\nSent: y\n" + ORIGIN_TEXT


def _corpus():
    origin = make_message("u/1", ORIGIN_TEXT, message_id="", subject="Noms")
    reply = make_message("u/2", REPLY_BODY, message_id="", subject="RE: Noms", sender="c.person@enron.com",
                         date="Tue, 06 Mar 2001 15:00:00 -0800")
    other = make_message("u/3", "We still have not received the confirmation from the pipeline.",
                         message_id="", subject="Confirms", date="Thu, 05 Apr 2001 09:00:00 -0800")
    return messages_by_id(origin, reply, other)


def _obs(mid, quote, label="nomination change", signal="instance"):
    return {"label": label, "message_id": mid, "quote": quote, "signal": signal}


class ValidateTest(unittest.TestCase):
    def setUp(self):
        self.messages = _corpus()
        self.origins = OriginIndex(self.messages)
        self.batch = {"batch_id": "b1", "message_ids": ["u/2", "u/3"]}

    def run_validation(self, observations):
        return validate_extraction(self.batch, {"batch_id": "b1", "observations": observations},
                                   self.messages, self.origins)

    def test_own_text_quote_accepted(self):
        result = self.run_validation([_obs("u/3", "We still have not received the confirmation")])
        self.assertEqual(result["accepted"][0]["section"], "own")
        self.assertFalse(result["needs_retry"])

    def test_quoted_text_is_reattributed_to_origin(self):
        accepted = self.run_validation([_obs("u/2", "re-run the nomination for meter 9747")])["accepted"][0]
        self.assertEqual((accepted["section"], accepted["message_id"], accepted["seen_in_message_id"]),
                         ("quoted", "u/1", "u/2"))

    def test_rejections_and_retry_threshold(self):
        result = self.run_validation([
            _obs("u/1", "re-run the nomination for meter 9747"),            # not in this batch
            _obs("u/3", "We have never received any confirmation at all"),   # paraphrase
            _obs("u/3", "We still have not received the confirmation", signal="panic"),
        ])
        self.assertEqual([r["reason"] for r in result["rejected"]],
                         ["message_not_in_batch", "quote_not_found", "bad_signal"])
        self.assertTrue(result["needs_retry"])

    def test_wrong_batch_id_is_schema_error(self):
        result = validate_extraction(self.batch, {"batch_id": "zz", "observations": []},
                                     self.messages, self.origins)
        self.assertEqual(result["schema_errors"], ["batch_id_mismatch"])
        self.assertTrue(result["needs_retry"])

    def test_verify_evidence_catches_tampering(self):
        good = {"message_id": "u/3", "quote": "We still have not received the confirmation"}
        bad = {"message_id": "u/3", "quote": "We have received the confirmation from them"}
        self.assertEqual(verify_evidence([good], self.messages), [])
        self.assertEqual(len(verify_evidence([bad, {"message_id": "nope", "quote": "x"}], self.messages)), 2)


GOOD_QUOTE = "We still have not received the confirmation"


class PendingTest(unittest.TestCase):
    def setUp(self):
        self.messages = _corpus()
        self.tmp = tempfile.TemporaryDirectory()
        self.work = Path(self.tmp.name)
        write_json(self.work / "batches" / "manifest.json", {"batch_ids": ["b1"]})
        write_json(self.work / "batches" / "b1.json",
                   {"batch_id": "b1", "message_ids": ["u/3"], "pages": ["batches/b1/page-1.txt"], "text": "T"})
        (self.work / "extract").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def write_extract(self, observations):
        (self.work / "extract" / "b1.json").write_text(
            json.dumps({"batch_id": "b1", "observations": observations}), encoding="utf-8")

    def plan(self):
        return [(p["attempt"], p["model"]) for p in pending_batches(self.work, self.messages)]

    def test_haiku_then_haiku_with_feedback_then_sonnet_then_stop(self):
        self.assertEqual(self.plan(), [(1, "haiku")])
        self.write_extract([_obs("u/3", GOOD_QUOTE), _obs("u/3", "totally invented sentence goes here")])
        self.assertEqual(self.plan(), [(2, "haiku")])
        prompt = pending_batches(self.work, self.messages)[0]["prompt"]
        self.assertIn("CORRECTION PASS", prompt)
        self.assertIn("reason=quote_not_found", prompt)
        self.write_extract([_obs("u/3", "still an invented sentence here")])
        self.assertEqual(self.plan(), [(3, "sonnet")])
        self.write_extract([_obs("u/3", "a third invented sentence here")])
        self.assertEqual(self.plan(), [])

    def test_correction_pass_keeps_earlier_accepted_and_archives_attempts(self):
        self.write_extract([_obs("u/3", GOOD_QUOTE), _obs("u/3", "totally invented sentence goes here")])
        pending_batches(self.work, self.messages)
        self.write_extract([_obs("u/3", "We still have not received the confirmation from the pipeline.",
                                 label="confirmation chase")])
        pending_batches(self.work, self.messages)
        record = json.loads((self.work / "validated" / "b1.json").read_text(encoding="utf-8"))
        self.assertEqual(len(record["accepted"]), 2)
        self.assertEqual(record["rejected_total"], 1)
        self.assertTrue((self.work / "extract" / "history" / "b1.attempt-2.json").exists())

    def test_fenced_json_is_accepted_garbage_is_schema_error(self):
        (self.work / "extract" / "b1.json").write_text(
            "```json\n" + json.dumps({"batch_id": "b1", "observations": [_obs("u/3", GOOD_QUOTE)]}) + "\n```",
            encoding="utf-8")
        self.assertEqual(self.plan(), [])
        (self.work / "extract" / "b1.json").write_text("Sure! Here is the JSON", encoding="utf-8")
        entry = pending_batches(self.work, self.messages)[0]
        self.assertIn("Produce the complete extraction again", entry["prompt"])


def _consolidation(artifact_type="sop"):
    return {"processes": [{
        "process_id": "nominations", "name": "Nomination changes", "description": "d",
        "labels": ["Nomination Change", "confirmation chase"], "automation_idea": "i",
        "artifact_type": artifact_type}, {
        "process_id": "empty", "name": "Nothing", "description": "d", "labels": ["never seen"],
        "automation_idea": "i", "artifact_type": "checklist"}]}


class AggregateScoreTest(unittest.TestCase):
    def setUp(self):
        self.messages = _corpus()
        origins = OriginIndex(self.messages)
        batch = {"batch_id": "b1", "message_ids": ["u/2", "u/3"]}
        extraction = {"batch_id": "b1", "observations": [
            _obs("u/2", "re-run the nomination for meter 9747"),
            _obs("u/3", "We still have not received the confirmation", label="Confirmation chase", signal="stall"),
            _obs("u/3", "We still have not received the confirmation", label="unmapped thing"),
        ]}
        self.validated = [validate_extraction(batch, extraction, self.messages, origins)]

    def test_inventory_counts_labels(self):
        inventory = {r["label_key"]: r for r in label_inventory(self.validated)}
        self.assertEqual(inventory["nomination change"]["observations"], 1)
        self.assertEqual(set(inventory), {"nomination change", "confirmation chase", "unmapped thing"})

    def test_processes_metrics_and_diagnostics(self):
        processes, diag = build_processes(_consolidation(), self.validated, self.messages)
        self.assertEqual(len(processes), 1)
        metrics = processes[0]["metrics"]
        # threads 'noms' (2001-03) and 'confirms' (2001-04): 2 dated occurrences over 2 months
        self.assertEqual((metrics["occurrences"], metrics["span_months"], metrics["monthly_rate"]),
                         (2, 2, "1.0000"))
        self.assertEqual(diag["dropped_processes_without_evidence"], ["empty"])
        self.assertEqual(diag["unmapped_labels"], [("unmapped thing", 1)])
        self.assertEqual(processes[0]["signals"], {"instance": 1, "stall": 1})
        self.assertEqual(processes[0]["stalls"]["gaps_measured"], 1)

    def test_every_counted_wait_names_its_two_messages(self):
        from pipeline.aggregate import _stalls

        def msg(i, date, subject="RE: Deal 42", sender="b.person@enron.com"):
            return make_message(f"w/{i}", "Any news on the confirmation for this deal?", subject=subject,
                                message_id="", date=date, sender=sender)
        thread = [msg(0, "Mon, 01 Jan 2001 09:00:00 -0800", subject="Deal 42", sender="a.person@enron.com"),
                  msg(1, "Fri, 05 Jan 2001 09:00:00 -0800"),                                   # reply after 96 h
                  msg(2, "Sat, 06 Jan 2001 09:00:00 -0800", sender="a.person@enron.com"),       # reply after 24 h
                  msg(3, "Mon, 08 Jan 2001 09:00:00 -0800", sender="a.person@enron.com"),       # same sender again
                  msg(4, "Wed, 10 Jan 2001 09:00:00 -0800", subject="Deal 42"),                 # not a reply
                  msg(5, "Mon, 30 Apr 2001 09:00:00 -0700", sender="a.person@enron.com")]       # months later
        stalls = _stalls(["deal 42"], {"deal 42": thread})
        self.assertEqual(stalls["gaps_measured"], 2)
        self.assertEqual(stalls["long_gaps"], len(stalls["long_waits"]))
        self.assertEqual([(w["waited_after"], w["answered_by"], w["gap_hours"]) for w in stalls["long_waits"]],
                         [("w/0", "w/1", 96.0)])

    def test_reply_subjects(self):
        from pipeline.textutil import is_reply_subject
        self.assertEqual([is_reply_subject(s) for s in ("RE: noms", "Re[2]: noms", "FW: RE: noms", "FW: noms",
                                                         "Calpine Daily Gas Nomination", "")],
                         [True, True, True, False, False, False])

    @staticmethod
    def _proc(pid, rate, occurrences, minutes=45, share=0.6):
        return {"process_id": pid, "name": pid.upper(), "minutes_per_occurrence": minutes,
                "automation_share": share, "metrics": {"monthly_rate": rate, "occurrences": occurrences}}

    def test_score_arithmetic_and_ranking(self):
        proc = self._proc("p", "12.5000", 40)
        scored = score_process(proc)
        # 12.5 x 45 / 60 x 0.6 = 5.625 -> 5.6 h; 5.6 x 85 = 476
        self.assertEqual((scored["hours_month"], scored["dollars_month"]), ("5.6", "476"))
        ranked = rank_opportunities([proc, self._proc("q", "100", 40)])
        self.assertEqual([r["process_id"] for r in ranked], ["q", "p"])
        self.assertEqual(Decimal(totals(ranked)["dollars_month"]),
                         sum(Decimal(r["dollars_month"]) for r in ranked))
        # q: 100 x 45/60 x 0.6 = 45 h -> $3825; running total ends at the grand total
        self.assertEqual([r["running_dollars_month"] for r in ranked], ["3825", "4301"])
        self.assertEqual([r["share_of_total_pct"] for r in ranked], ["89", "11"])
        self.assertEqual(ranked[-1]["running_share_pct"], "100")

    def test_draft_rule_needs_enough_occurrences_and_caps_at_top_n(self):
        thin = self._proc("thin", "500", config.DRAFT_MIN_OCCURRENCES - 1)   # richest, but anecdotal
        solid = [self._proc(f"p{i}", str(100 - i), config.DRAFT_MIN_OCCURRENCES) for i in range(config.MAX_DRAFTS + 2)]
        ranked = {r["process_id"]: r for r in rank_opportunities([thin] + solid)}
        self.assertEqual((ranked["thin"]["rank"], ranked["thin"]["draft_eligible"], ranked["thin"]["draft_artifact"]),
                         (1, False, False))
        self.assertEqual([pid for pid, r in sorted(ranked.items(), key=lambda kv: kv[1]["rank"]) if r["draft_artifact"]],
                         [f"p{i}" for i in range(config.MAX_DRAFTS)])
        self.assertIn(f"at least {config.DRAFT_MIN_OCCURRENCES}", totals(list(ranked.values()))["draft_rule"])

    def test_unstable_grouping_is_not_drafted(self):
        shaky = {**self._proc("shaky", "500", config.DRAFT_MIN_OCCURRENCES), "support": config.MIN_SUPPORT_TO_DRAFT - 0.01}
        steady = {**self._proc("steady", "100", config.DRAFT_MIN_OCCURRENCES), "support": config.MIN_SUPPORT_TO_DRAFT}
        ranked = {r["process_id"]: r for r in rank_opportunities([shaky, steady])}
        self.assertEqual((ranked["shaky"]["rank"], ranked["shaky"]["draft_artifact"]), (1, False))
        self.assertTrue(ranked["steady"]["draft_artifact"])

    def test_consolidation_schema(self):
        self.assertEqual(consolidation_errors(_consolidation()), [])
        self.assertEqual(consolidation_errors(_consolidation(artifact_type="memo")), ["process[0]: bad_artifact_type"])


if __name__ == "__main__":
    unittest.main()


class ActorOrderTest(unittest.TestCase):
    def test_ties_are_ordered_by_address(self):
        from collections import Counter
        from pipeline.aggregate import _top
        self.assertEqual(_top(Counter({"b@x": 2, "c@x": 1, "a@x": 2})), [("a@x", 2), ("b@x", 2), ("c@x", 1)])
