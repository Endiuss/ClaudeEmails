"""Dashboard data layer and HTTP server, on a tiny corpus built through the real pipeline."""
import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import quote as urlquote

from dashboard.data import DashboardData
from dashboard.server import serve
from pipeline.batch import run_batching
from pipeline.ingest import load_messages, run_ingest
from pipeline.jsonio import write_json
from pipeline.report import write_report
from pipeline.validate import pending_batches
from tests.helpers import raw_email, write_corpus, write_estimates

QUOTE = "We still have not received the confirmation"
QP_BODY = "Please re-run the nomination for meter 9747 before noon or we will miss the=\n deadline again."


def build_fixture(root: Path) -> tuple[Path, Path, Path]:
    corpus = write_corpus(root / "corpus", {
        "u/inbox/1": raw_email(QUOTE + " from the pipeline.", message_id="<1@x>", subject="Confirms"),
        "u/inbox/2": raw_email(QUOTE + " from the pipeline.", message_id="<1@x>", subject="Confirms"),
        "u/inbox/3": raw_email(QP_BODY, message_id="<3@x>", subject="Noms", encoding="quoted-printable",
                               date="Tue, 06 Mar 2001 09:00:00 -0800"),
    })
    work, out = root / "work", root / "out"
    run_ingest(corpus, work)
    manifest = run_batching(list(load_messages(work).values()), work)
    batch_id = manifest["batch_ids"][0]
    (work / "extract").mkdir()
    (work / "extract" / f"{batch_id}.json").write_text(json.dumps({"batch_id": batch_id, "observations": [
        {"label": "confirmation chase", "message_id": "u/inbox/1", "quote": QUOTE, "signal": "stall"},
        {"label": "nomination change", "message_id": "u/inbox/3",
         "quote": "before noon or we will miss the deadline again", "signal": "instance"}]}), encoding="utf-8")
    pending_batches(work, load_messages(work))
    write_json(work / "consolidation.json", {"processes": [{
        "process_id": "noms", "name": "Nominations", "description": "d",
        "labels": ["confirmation chase", "nomination change"], "automation_idea": "i", "artifact_type": "sop"}]})
    write_estimates(work, load_messages(work), minutes=(20, 30, 45))
    write_report(work, out, load_messages(work))
    return corpus, work, out


class DashboardTestBase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        corpus, work, out = build_fixture(Path(cls.tmp.name))
        cls.data = DashboardData(work_dir=work, out_dir=out, corpus_dir=corpus)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()


class DataTest(DashboardTestBase):
    def test_summary_carries_report_figures_unchanged(self):
        s = self.data.summary()
        self.assertEqual(s["totals"]["dollars_month"], self.data.report["totals"]["dollars_month"])
        self.assertEqual((s["corpus"]["files"], s["corpus"]["duplicates"]), (3, 1))
        self.assertNotIn("evidence", s["processes"][0])

    def test_process_carries_median_estimate_and_its_runs(self):
        p = self.data.process("noms")["process"]
        self.assertEqual(p["minutes_per_occurrence"], 30)
        self.assertEqual(p["estimate"]["minutes_values"], [20, 30, 45])

    def test_process_groups_evidence_by_thread(self):
        p = self.data.process("noms")
        self.assertEqual([g["thread"] for g in p["threads"]], ["Confirms", "Noms"])
        self.assertEqual(len(p["threads"]), p["process"]["metrics"]["occurrences"])
        self.assertIsNone(self.data.process("nope"))

    def test_message_highlights_focus_quote_and_lists_copies(self):
        m = self.data.message("u/inbox/1", QUOTE)
        focus = [hl for hl in m["highlights"] if hl["focus"]]
        self.assertEqual(m["body"][focus[0]["start"]:focus[0]["end"]], QUOTE)
        self.assertEqual(m["copies"], ["u/inbox/2"])
        self.assertEqual(self.data.message("u/inbox/2", None)["duplicate_of"], "u/inbox/1")

    def test_quoted_printable_message_shows_decoded_body_and_raw_file(self):
        m = self.data.message("u/inbox/3", "before noon or we will miss the deadline again")
        self.assertTrue(any(hl["focus"] for hl in m["highlights"]))
        self.assertIn("the deadline again", m["body"])
        self.assertIn("the=\n deadline", m["raw"])
        self.assertEqual(m["encoding"], "quoted-printable")

    def test_unknown_ids_are_none(self):
        self.assertIsNone(self.data.message("../../pipeline/config.py", None))
        self.assertIsNone(self.data.artifact("noms"))


class ServerTest(DashboardTestBase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.httpd = serve(0, cls.data)
        cls.port = cls.httpd.server_address[1]
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()
        super().tearDownClass()

    def get(self, path: str, host: str | None = None) -> tuple[int, str, str]:
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}{path}")
        if host:
            req.add_header("Host", host)
        try:
            with urllib.request.urlopen(req, timeout=5) as res:
                return res.status, res.headers.get("Content-Type", ""), res.read().decode("utf-8")
        except urllib.error.HTTPError as err:
            with err:
                return err.code, err.headers.get("Content-Type", ""), err.read().decode("utf-8")

    def test_page_assets_and_api(self):
        self.assertEqual(self.get("/")[0], 200)
        self.assertIn("javascript", self.get("/static/app.js")[1])
        status, ctype, body = self.get("/api/summary")
        self.assertEqual((status, ctype.split(";")[0]), (200, "application/json"))
        self.assertEqual(json.loads(body)["opportunities"][0]["process_id"], "noms")
        status, _, body = self.get(f"/api/message?id={urlquote('u/inbox/1', safe='')}&quote={urlquote(QUOTE)}")
        self.assertEqual(status, 200)
        self.assertTrue(json.loads(body)["highlights"][0]["focus"])

    def test_traversal_unknown_and_foreign_host_are_refused(self):
        self.assertEqual(self.get("/static/../server.py")[0], 404)
        self.assertEqual(self.get("/static/data.py")[0], 404)
        self.assertEqual(self.get(f"/api/message?id={urlquote('../../README.md', safe='')}")[0], 404)
        self.assertEqual(self.get("/api/process?id=nope")[0], 404)
        self.assertEqual(self.get("/api/summary", host="evil.example.com")[0], 403)


if __name__ == "__main__":
    unittest.main()
