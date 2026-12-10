import unittest

from pipeline.citations import locate, quote_shape_error
from pipeline.textutil import condense_tables, normalize_subject, split_own_quoted


class SplitOwnQuotedTest(unittest.TestCase):
    def test_outlook_original_message_starts_quoted_section(self):
        body = "Please fix the nom.\n\n\t\t-----Original Message-----\n\t\tFrom:\tX\n\t\tSent:\tToday\nold text"
        own, quoted = split_own_quoted(body)
        self.assertEqual(own, "Please fix the nom.")
        self.assertTrue(quoted.startswith("-----Original Message-----"))

    def test_lotus_forward_block_starts_quoted_section(self):
        body = ("Daren, do you want to wait on these?\n"
                "---------------------- Forwarded by Tom Acton/Corp/Enron on 04/03/2000 09:16 AM ----\n"
                "Vance L Taylor@ECT\n03/29/2000 04:44 PM\nTo: Tom Acton\n\nThe nomination changed.")
        own, quoted = split_own_quoted(body)
        self.assertEqual(own, "Daren, do you want to wait on these?")
        self.assertIn("The nomination changed.", quoted)

    def test_angle_bracket_reply_starts_quoted_section(self):
        own, quoted = split_own_quoted("Agreed.\n> earlier line\n> more")
        self.assertEqual((own, quoted), ("Agreed.", "> earlier line\n> more"))

    def test_plain_body_has_no_quoted_section(self):
        self.assertEqual(split_own_quoted("  just text \n"), ("just text", ""))


class SubjectTest(unittest.TestCase):
    def test_strips_reply_and_forward_prefixes_repeatedly(self):
        self.assertEqual(normalize_subject("RE: FW: Re:  Daily   Noms"), "daily noms")
        self.assertEqual(normalize_subject("Fwd[2]: X"), "x")


class CondenseTablesTest(unittest.TestCase):
    def test_long_table_is_condensed_short_one_kept(self):
        rows = [f"  {1000 + i}  HPL  TXU-{i:04d}  1/1/2001  {i}  {i}  PENDING" for i in range(30)]
        text, tables = condense_tables("Header line\n" + "\n".join(rows) + "\nDaren")
        self.assertEqual(tables, [{"start_line": 1, "rows": 30}])
        self.assertIn("23 table rows elided", text)
        self.assertIn(rows[0], text)
        self.assertIn(rows[-1], text)
        self.assertNotIn(rows[10], text)
        short, none = condense_tables("\n".join(rows[:5]))
        self.assertEqual((short, none), ("\n".join(rows[:5]), []))


class LocateTest(unittest.TestCase):
    TEXT = ("I recently received this nomination and the total package of gas for the \n"
            "aforementioned changed as follows:\n> quoted we can not confirm the volumes")

    def test_matches_across_line_wrap(self):
        self.assertIsNotNone(locate(self.TEXT, "the total package of gas for the aforementioned changed"))

    def test_matches_across_reply_markers(self):
        self.assertIsNotNone(locate("we can not\n> confirm the volumes today", "we can not confirm the volumes"))

    def test_folds_typographic_quotes(self):
        self.assertIsNotNone(locate("I've made the change in my spreadsheet", "I’ve made the change in my"))

    def test_rejects_paraphrase_case_change_and_elision(self):
        self.assertIsNone(locate(self.TEXT, "the total amount of gas for the aforementioned changed"))
        self.assertIsNone(locate(self.TEXT, "The Total package of gas for the aforementioned"))
        self.assertIsNone(locate(self.TEXT, "received this nomination ... changed as follows"))

    def test_shape_rules(self):
        self.assertEqual(quote_shape_error("Thanks"), "quote_too_short")
        self.assertEqual(quote_shape_error("x " * 300), "quote_too_long")
        self.assertIsNone(quote_shape_error("the total package of gas changed"))


if __name__ == "__main__":
    unittest.main()
