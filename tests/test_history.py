"""Run with python3 -m unittest discover -s tests."""
from datetime import datetime, timezone, timedelta
from pathlib import Path
import runpy
import unittest

module = runpy.run_path(str(Path(__file__).resolve().parents[1] /
    "custom_components/rachio_local/run_history.py"))
observe = module["observe_run"]


class HistoryTest(unittest.TestCase):
    def test_running_and_restored(self):
        now = datetime.now(timezone.utc)
        later = now + timedelta(hours=1)
        idle = observe({}, False, now)
        self.assertNotIn("last_observed_run", idle)
        first = observe(idle, True, now)
        self.assertEqual(first["last_observed_run"], now.isoformat())
        self.assertEqual(observe(dict(first), True, later), first)
        stopped = observe(first, False, later)
        self.assertEqual(stopped["last_observed_run"], now.isoformat())
        self.assertEqual(observe(stopped, True, later)["last_observed_run"], later.isoformat())

    def test_attributes(self):
        rows = [{"id": "a", "enabled": False, "totalDuration": 0, "summary": None}]
        self.assertEqual(module["attributes"](rows, "a"), {"enabled": False, "total_duration": 0})
        self.assertEqual(module["attributes"](rows, "b"), {})
