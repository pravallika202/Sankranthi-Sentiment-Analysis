import json
import os
import unittest

class TestSankranthiResearch(unittest.TestCase):

    def test_report_exists(self):
        self.assertTrue(
            os.path.exists("data/sankranthi_2027_report.json")
        )

    def test_json_valid(self):
        with open(
            "data/sankranthi_2027_report.json",
            "r",
            encoding="utf-8"
        ) as file:
            report = json.load(file)

        self.assertIsInstance(report, dict)

    def test_five_states(self):
        with open(
            "data/sankranthi_2027_report.json",
            "r",
            encoding="utf-8"
        ) as file:
            report = json.load(file)

        self.assertEqual(len(report["states"]), 5)

if __name__ == "__main__":
    unittest.main()