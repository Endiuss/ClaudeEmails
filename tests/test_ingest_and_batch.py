import tempfile
import unittest
from pathlib import Path

from pipeline import config
from pipeline.batch import build_batches, model_view, model_views, run_batching
from pipeline.ingest import dedupe, load_messages, run_ingest
from pipeline.jsonio import read_json, read_jsonl
from tests.helpers import make_message, raw_email, write_corpus


class ParseTest(unittest.TestCase):
    def test_dates_ok_missing_and_out_of_range(self):
        ok = make_message("a/1", "body text here")
        missing = make_message("a/2", "body text here", date=None)
        future = make_message("a/3", "body", date="Sat, 01 Jan 2031 00:00:00 -0800")
        self.assertEqual((ok.date_status, ok.month), ("ok", "2001-03"))
        self.assertEqual((missing.date_status, missing.date), ("missing", None))
        self.assertEqual((future.date_status, future.month), ("out_of_range", None))

    def test_quoted_printable_is_decoded(self):
        m = make_message("a/1", "soft=\nbreak and caf=3D here", encoding="quoted-printable")
        self.assertEqual(m.body, "softbreak and caf= here")

    def test_header_folding_and_thread_key(self):
        m = parse = make_message("a/1", "x", to="a@enron.com,\n\tb@enron.com", subject="RE: Daily Noms")
        self.assertEqual(parse.to, ("a@enron.com", "b@enron.com"))
        self.assertEqual(m.thread_key, "daily noms")
        self.assertEqual(make_message("a/2", "x", subject="").thread_key, "msg:a/2")


class DedupeTest(unittest.TestCase):
    def test_same_content_collapses_to_dated_lowest_path(self):
        a = make_message("inbox/10", "same body", message_id="")
        b = make_message("inbox/9", "same body", message_id="<other@x>")
        out = {m.id: m for m in dedupe([a, b])}
        self.assertIsNone(out["inbox/9"].duplicate_of)
        self.assertEqual(out["inbox/10"].duplicate_of, "inbox/9")

    def test_same_message_id_collapses(self):
        a = make_message("x/1", "one body", message_id="<dup@x>")
        b = make_message("x/2", "different body", message_id="<dup@x>")
        self.assertEqual(dedupe([a, b])[1].duplicate_of, "x/1")

    def test_recurring_message_on_different_dates_is_kept(self):
        a = make_message("x/1", "daily report attached", message_id="")
        b = make_message("x/2", "daily report attached", message_id="",
                         date="Tue, 06 Mar 2001 09:00:00 -0800")
        self.assertTrue(all(m.duplicate_of is None for m in dedupe([a, b])))

    def test_timezone_shifted_copy_and_cross_mailbox_broadcast_collapse(self):
        a = make_message("f/2154", "same nom body", message_id="", date="Mon, 9 Apr 2001 07:15:00 -0700")
        b = make_message("f/189", "same nom body", message_id="", date="Mon, 9 Apr 2001 17:15:00 -0700")
        c = make_message("w/9", "same nom body", message_id="", sender="no.address@enron.com",
                         date="Mon, 9 Apr 2001 20:00:00 -0700")
        out = {m.id: m.duplicate_of for m in dedupe([a, b, c])}
        self.assertEqual(out, {"f/189": None, "f/2154": "f/189", "w/9": "f/189"})

    def test_same_text_days_apart_is_recurrence_not_duplicate(self):
        a = make_message("r/1", "daily gas report", message_id="", date="Thu, 27 Jul 2000 00:26:00 -0700")
        b = make_message("r/2", "daily gas report", message_id="", date="Mon, 31 Jul 2000 00:20:00 -0700")
        self.assertEqual([m.duplicate_of for m in dedupe([a, b])], [None, None])
        daily = make_message("r/3", "daily gas report", message_id="", date="Fri, 28 Jul 2000 00:26:00 -0700")
        self.assertEqual([m.duplicate_of for m in dedupe([a, daily])], [None, None])

    def test_empty_message_id_never_groups(self):
        a = make_message("x/1", "first", message_id="")
        b = make_message("x/2", "second", message_id="")
        self.assertTrue(all(m.duplicate_of is None for m in dedupe([a, b])))


class IngestRunTest(unittest.TestCase):
    def test_run_writes_outputs_and_skips_unchanged_corpus(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            corpus = write_corpus(root / "corpus", {
                "u/inbox/1": raw_email("hello there team", message_id="<1@x>"),
                "u/inbox/2": raw_email("hello there team", message_id="<1@x>"),
            })
            work = root / "work"
            first = run_ingest(corpus, work)
            self.assertEqual((first["messages"], first["canonical"]), (2, 1))
            stamp = (work / "messages.jsonl").stat().st_mtime_ns
            run_ingest(corpus, work)
            self.assertEqual((work / "messages.jsonl").stat().st_mtime_ns, stamp)
            logs = read_jsonl(work / "logs" / "run.jsonl")
            self.assertEqual([e["cached"] for e in logs], [False, True])
            self.assertEqual(set(load_messages(work)), {"u/inbox/1", "u/inbox/2"})


class BatchTest(unittest.TestCase):
    def _thread(self, prefix: str, subject: str, n: int, size: int):
        return [make_message(f"{prefix}/{i}", "word " * size, subject=subject, message_id="",
                             date=f"Mon, {i + 1:02d} Jan 2001 09:00:00 -0800") for i in range(n)]

    def test_budget_respected_threads_kept_together_and_ids_stable(self):
        messages = self._thread("a", "alpha", 3, 400) + self._thread("b", "beta", 3, 400)
        budget = 2 * sum(len(model_view(m)) for m in messages[:3]) // config.CHARS_PER_TOKEN
        batches = build_batches(messages, budget=budget)
        for b in batches:
            self.assertLessEqual(b.est_tokens, budget)
        flattened = [mid for b in batches for mid in b.message_ids]
        self.assertEqual(sorted(flattened), sorted(m.id for m in messages))
        self.assertEqual([b.batch_id for b in build_batches(messages, budget=budget)],
                         [b.batch_id for b in batches])

    def test_thread_that_fits_is_not_split(self):
        messages = self._thread("a", "alpha", 2, 50) + self._thread("b", "beta", 2, 50)
        one_thread = sum(len(model_view(m)) for m in messages[:2]) // config.CHARS_PER_TOKEN + 10
        batches = build_batches(messages, budget=one_thread)
        self.assertEqual([set(x.split("/")[0] for x in b.message_ids) for b in batches], [{"a"}, {"b"}])

    def test_oversize_thread_is_split_and_duplicates_excluded(self):
        messages = self._thread("a", "alpha", 4, 400)
        dup = make_message("z/1", "word " * 400, subject="alpha", message_id="",
                           date="Mon, 01 Jan 2001 09:00:00 -0800")
        all_msgs = dedupe(messages + [dup])
        small = len(model_view(messages[0])) // config.CHARS_PER_TOKEN + 5
        batches = build_batches(all_msgs, budget=small)
        self.assertEqual(len(batches), 4)
        self.assertNotIn("z/1", [mid for b in batches for mid in b.message_ids])

    def test_run_batching_writes_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            manifest = run_batching(self._thread("a", "alpha", 2, 20), work)
            self.assertEqual(manifest["messages_covered"], 2)
            stored = read_json(work / "batches" / f"{manifest['batch_ids'][0]}.json")
            self.assertEqual(stored["message_ids"], ["a/0", "a/1"])


class ChunkingTest(unittest.TestCase):
    """Long own text is split into parts, never cut: every character reaches the model."""

    def _long_message(self, lines: int = 900):
        desks = ("east", "west", "gulf", "texas", "central", "power", "storage")
        body = "\n".join(f"Line for the {desks[i % 7]} desk: please confirm the nomination before noon."
                          for i in range(lines))
        return make_message("big/1", body, subject="Position report", message_id="")

    @staticmethod
    def _own_section(view: str) -> str:
        own = view.split("--- own text ---\n", 1)[1]
        return own.split("\n--- quoted/forwarded text", 1)[0].removesuffix("\n")

    def test_short_message_is_one_view_without_part_line(self):
        m = make_message("s/1", "Please send the noms by noon.")
        views = model_views(m)
        self.assertEqual(len(views), 1)
        self.assertNotIn("Part:", views[0])
        self.assertEqual(model_view(m), views[0])

    def test_long_own_text_is_split_into_parts_and_nothing_is_lost(self):
        m = self._long_message()
        self.assertGreater(len(m.model_own_text), config.MAX_OWN_CHARS)
        views = model_views(m)
        self.assertGreater(len(views), 1)
        sections = [self._own_section(v) for v in views]
        self.assertTrue(all(len(s) <= config.MAX_OWN_CHARS for s in sections))
        self.assertEqual("\n".join(sections), m.model_own_text)
        self.assertNotIn("truncated", "".join(views))
        for i, view in enumerate(views, start=1):
            self.assertTrue(view.startswith("=== MESSAGE id=big/1\n"))
            self.assertIn(f"Part: {i} of {len(views)}", view)

    def test_parts_split_at_line_breaks(self):
        sections = [self._own_section(v) for v in model_views(self._long_message())]
        self.assertTrue(all(s.startswith("Line ") and s.endswith(".") for s in sections))

    def test_text_without_line_breaks_is_still_split_without_loss(self):
        m = make_message("w/1", "x" * (config.MAX_OWN_CHARS * 2 + 5), message_id="")
        sections = [self._own_section(v) for v in model_views(m)]
        self.assertEqual(len(sections), 3)
        self.assertEqual("".join(sections), m.model_own_text)

    def test_batches_carry_every_part_and_count_the_message_once(self):
        m = self._long_message()
        parts = len(model_views(m))
        budget = max(len(v) for v in model_views(m)) // config.CHARS_PER_TOKEN + 5
        batches = build_batches([m], budget=budget)
        self.assertEqual(sum(b.text.count("=== MESSAGE id=big/1") for b in batches), parts)
        self.assertTrue(all(b.message_ids == ("big/1",) for b in batches))
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(run_batching([m], Path(tmp))["messages_covered"], 1)


if __name__ == "__main__":
    unittest.main()
