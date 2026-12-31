"""Automated tests: all run without an API key or network connection."""

import io
import json
import os
import unittest
from unittest.mock import patch

from app import demo_triage, llm_triage, validate_issue


class TriageTests(unittest.TestCase):
    def test_login_report(self):
        issue = demo_triage("Cannot log in.\n1. Open login screen.\n2. Submit credentials.")
        self.assertEqual(issue["severity"], "high")
        self.assertEqual(issue["category"], "authentication")
        self.assertEqual(issue["steps_to_reproduce"], ["Open login screen.", "Submit credentials."])

    def test_outage(self):
        self.assertEqual(demo_triage("Service outage affects all users.")["severity"], "critical")

    def test_cosmetic(self):
        issue = demo_triage("The button is misaligned.")
        self.assertEqual((issue["severity"], issue["category"]), ("low", "UI"))

    def test_no_steps_are_invented(self):
        self.assertEqual(demo_triage("Dashboard is slow.")["steps_to_reproduce"], [])

    def test_long_title(self):
        self.assertLessEqual(len(demo_triage("a" * 500)["title"]), 100)

    def test_empty_report(self):
        with self.assertRaises(ValueError):
            demo_triage("   ")

    def test_oversized_report(self):
        with self.assertRaises(ValueError):
            demo_triage("a" * 4001)

    def test_wrong_schema(self):
        with self.assertRaises(ValueError):
            validate_issue({"title": "Unexpected"})

    def test_wrong_severity(self):
        issue = demo_triage("Dashboard is slow.")
        issue["severity"] = "urgent"
        with self.assertRaises(ValueError):
            validate_issue(issue)

    @patch.dict(os.environ, {}, clear=True)
    def test_missing_api_config(self):
        with self.assertRaises(ValueError):
            llm_triage("Dashboard is slow.")

    @patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-only", "OPENROUTER_MODEL": "demo/free:free"})
    @patch("app.urlopen")
    def test_live_response_without_network(self, fake_urlopen):
        issue = demo_triage("Dashboard is slow.")
        response = {"choices": [{"message": {"content": json.dumps(issue)}}]}
        fake_urlopen.return_value = io.BytesIO(json.dumps(response).encode("utf-8"))
        self.assertEqual(llm_triage("Dashboard is slow."), issue)
        request = fake_urlopen.call_args.args[0]
        payload = json.loads(request.data)
        self.assertEqual(payload["response_format"], {"type": "json_object"})
        self.assertEqual(payload["messages"][1]["content"], "Dashboard is slow.")

    @patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-only", "OPENROUTER_MODEL": "demo/free:free"})
    @patch("app.urlopen")
    def test_malformed_model_response(self, fake_urlopen):
        fake_urlopen.return_value = io.BytesIO(b'{"choices":[{"message":{"content":"not JSON"}}]}')
        with self.assertRaises(ValueError):
            llm_triage("Dashboard is slow.")


if __name__ == "__main__":
    unittest.main()
