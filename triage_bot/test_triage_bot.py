import unittest
from triage_bot import triage


class TestTriage(unittest.TestCase):

    def test_p1_single_keyword(self):
        self.assertEqual(triage("system outage"), "P1")

    def test_p2_single_keyword(self):
        self.assertEqual(triage("login page has a bug"), "P2")

    def test_p3_no_keywords(self):
        self.assertEqual(triage("I have a question about the dashboard"), "P3")

    def test_p1_beats_p2(self):
        self.assertEqual(triage("critical bug in production"), "P1")

    def test_p1_beats_p3(self):
        self.assertEqual(triage("urgent help needed"), "P1")

    def test_empty_string_is_p3(self):
        self.assertEqual(triage(""), "P3")

    def test_unknown_message_is_p3(self):
        self.assertEqual(triage("hello there"), "P3")

    def test_case_insensitive(self):
        self.assertEqual(triage("OUTAGE ON PRODUCTION"), "P1")

    def test_multiple_p1_keywords(self):
        self.assertEqual(triage("emergency crash incident"), "P1")

    def test_punctuation_adjacent_to_keyword(self):
        # BUG: triage() tokenizes with str.split(), which splits on whitespace
        # only. "outage," keeps its trailing comma and never matches the keyword
        # "outage", so the whole message silently falls through to P3.
        self.assertEqual(triage("We have an outage, it was a failure!"), "P1")


if __name__ == "__main__":
    unittest.main()
