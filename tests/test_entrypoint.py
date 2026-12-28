"""Run with: python -m unittest discover -s tests -v (inside the action image)."""

import tempfile
import unittest
from pathlib import Path

from fixture_api import FixtureAPI


class RetiredEntrypointTests(unittest.TestCase):
    def run_action(self, *arguments):
        with tempfile.TemporaryDirectory() as directory, FixtureAPI() as api:
            Path(directory, "guide.md").write_text("Fixture documentation")
            result = api.run(*arguments, cwd=directory)
            return result, api

    def check_fails_with_retirement_message(self, result, api):
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        lines = result.stdout.splitlines()
        self.assertEqual(len(lines), 1, result.stdout)
        self.assertTrue(lines[0].startswith("::error title=opper-index-action is retired::"), lines[0])
        self.assertIn("shut down knowledge bases on 2026-11-15", lines[0])
        self.assertIn("support@opper.ai", lines[0])
        self.assertNotIn("fixture-api-key", result.stdout + result.stderr)
        self.assertEqual(api.requests, [], "the retired action must not call Opper")

    def test_fails_before_any_request_with_the_action_arguments(self):
        result, api = self.run_action("fixture-api-key", "fixture-index", ".", ".md .txt")
        self.check_fails_with_retirement_message(result, api)

    def test_fails_the_same_way_without_arguments(self):
        result, api = self.run_action()
        self.check_fails_with_retirement_message(result, api)


if __name__ == "__main__":
    unittest.main()
