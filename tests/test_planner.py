"""
Automated Pytest Suite for MomFlow AI Planner Engine
Tests Rescue Mode recalculation, energy level adjustments, and critical task preservation.
"""

import sys
import os
import unittest

# Ensure parent directory is in path for module imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from planner import MomFlowPlanner, PotCategory, PriorityLevel

class TestMomFlowPlanner(unittest.TestCase):
    def test_initial_planner_state(self):
        planner = MomFlowPlanner(baby_age_months=6.0)
        stats = planner.get_summary_stats()
        self.assertGreater(stats["total_tasks"], 0)
        self.assertEqual(stats["energy_level"], 3)
        self.assertEqual(stats["deferred_tasks"], 0)

    def test_rescue_mode_preserves_critical_tasks(self):
        planner = MomFlowPlanner(baby_age_months=6.0)
        summary = planner.trigger_rescue_mode("Baby woke up early from nap crying")
        
        self.assertIsNotNone(summary)
        self.assertGreater(summary.saved_time_mins, 0)
        self.assertGreater(len(summary.deferred_tasks), 0)
        
        for task in summary.kept_tasks:
            self.assertTrue(task.priority in [PriorityLevel.CRITICAL, PriorityLevel.IMPORTANT] or task.is_completed)

    def test_rescue_mode_defers_optional_tasks(self):
        planner = MomFlowPlanner(baby_age_months=6.0)
        summary = planner.trigger_rescue_mode("Unexpected client call extended")
        
        deferred_ids = [t.id for t in summary.deferred_tasks]
        optional_tasks = [t for t in planner.tasks if t.priority == PriorityLevel.OPTIONAL]
        for opt_task in optional_tasks:
            self.assertIn(opt_task.id, deferred_ids)

    def test_energy_level_adjustment(self):
        planner = MomFlowPlanner(baby_age_months=6.0)
        planner.set_energy_level(1)
        self.assertEqual(planner.energy_level, 1)
        
        summary = planner.trigger_rescue_mode("Exhausted from bad sleep night")
        self.assertTrue("deferred" in summary.explanation.lower() or summary.saved_time_mins > 0)

if __name__ == "__main__":
    unittest.main()

