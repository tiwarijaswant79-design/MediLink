import json
import unittest
from pathlib import Path

from tools.validate_summary import validate

ROOT = Path(__file__).resolve().parents[1]

class SummaryValidatorTests(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads((ROOT / "examples" / "synthetic-emergency-summary.json").read_text(encoding="utf-8"))

    def test_synthetic_example_is_valid(self):
        self.assertEqual(validate(self.sample), [])

    def test_missing_required_field_is_rejected(self):
        bad = dict(self.sample)
        bad.pop("profile_id")
        self.assertTrue(any("profile_id" in item for item in validate(bad)))

    def test_invalid_timestamp_is_rejected(self):
        bad = dict(self.sample)
        bad["issued_at"] = "yesterday"
        self.assertTrue(any("issued_at" in item for item in validate(bad)))

    def test_unexpected_field_is_rejected(self):
        bad = dict(self.sample)
        bad["national_id"] = "DO-NOT-STORE"
        self.assertTrue(any("unexpected properties" in item for item in validate(bad)))

    def test_oversized_allergy_list_is_rejected(self):
        bad = json.loads(json.dumps(self.sample))
        bad["emergency_summary"]["allergies"] = bad["emergency_summary"]["allergies"] * 13
        self.assertTrue(any("maximum item count" in item for item in validate(bad)))

if __name__ == "__main__":
    unittest.main()
