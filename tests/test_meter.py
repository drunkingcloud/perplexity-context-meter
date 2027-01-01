import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "context-meter" / "scripts"))
import meter


class FakeEncoder:
    encode_ordinary = staticmethod(list)


class Tests(unittest.TestCase):
    def test_url(self):
        sid = "00000000-0000-4000-8000-000000000001"
        self.assertEqual(meter.session_id("https://www.perplexity.ai/computer/tasks/" + sid), sid)
        for value in ["last", "--help", "https://example.com/computer/tasks/" + sid]:
            with self.assertRaises(meter.AuditError):
                meter.session_id(value)

    def test_alias(self):
        task = dict(type="task", task_id="internal")
        args = ("public", {"id": "internal"}, {"id": "public"})
        meter.verify(*args, [task])
        for bad in [[], [task, task], [task, dict(type="item", task_id="wrong")]]:
            with self.assertRaises(meter.AuditError):
                meter.verify(*args, bad)

    def test_content(self):
        msg = dict(type="item", kind="user_message", turn=1, id="a", text="私密样例")
        rows = [msg, msg, dict(type="item", kind="answer_markdown", turn=1,
                              markdown="ok", text="ignored"),
                dict(type="item", kind="step", turn=1, detail={"a": "中"}),
                dict(type="item", kind="step", turn=2)]
        r = meter.summarize(rows, FakeEncoder(), 80)
        self.assertEqual(r["total"], 4 + 2 + len('{"a":"中"}'))
        self.assertEqual(r["missing_details"], 1)
        self.assertEqual((r["answered"], r["unanswered"]), (1, 1))
        self.assertNotIn("私密样例", json.dumps(r, ensure_ascii=False))

    def test_window(self):
        rows = [dict(type="item", kind="answer_markdown", turn=i, markdown="x"*i)
                for i in range(1, 8)]
        r = meter.summarize(rows, FakeEncoder(), 14)
        self.assertEqual(r["percent"], 200)
        self.assertEqual(r["mean_last5_answered"], 5)
        self.assertEqual(r["recent"][0]["cumulative"], 6)
        self.assertEqual(len(r["recent"]), 5)

    def test_empty(self):
        r = meter.summarize([], FakeEncoder(), 1)
        self.assertEqual(r["total"], 0)
        self.assertIsNone(r["mean_last5_answered"])
