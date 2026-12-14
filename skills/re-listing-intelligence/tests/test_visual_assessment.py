import json
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_visual_assessment as vva

FIX = Path(__file__).resolve().parent / "fixtures" / "visual-assessment"

def load(name):
    return json.loads((FIX / (name + ".json")).read_text(encoding="utf-8"))

class VisualAssessment(unittest.TestCase):
    def test_evidence_present(self):
        r = vva.run(load("evidence-present"))
        self.assertEqual(r["visual_evidence_label"], "ok")
        self.assertEqual(r["listings"][0]["evidence_coverage_pct"], 100)
        self.assertEqual(r["comparison_issues"], [])
    def test_missing_photos_is_provisional_and_blocks_classification(self):
        r = vva.run(load("missing-photos"))
        self.assertEqual(r["listings_without_reviewed_photos"], ["S1"])
        self.assertEqual(r["visual_evidence_label"], "invalid")
        self.assertTrue(any("subject photos not reviewed" in i for i in r["comparison_issues"]))
        d = load("missing-photos"); d["comparisons"][0]["provisional"] = True
        r = vva.run(d)
        self.assertEqual(r["comparison_issues"], [])
        self.assertEqual(r["visual_evidence_label"], "provisional")
    def test_ratings_without_photos_rejected(self):
        d = load("missing-photos"); d["listings"][0]["ratings"]["kitchen"] = 3
        d["listings"][0]["rating_evidence"]["kitchen"] = "from remarks"
        r = vva.run(d)
        self.assertEqual(r["listings"][0]["status"], "invalid")
    def test_photos_reviewed_cannot_exceed_available(self):
        d = load("evidence-present"); d["listings"][0]["photos_reviewed"] = 31
        with self.assertRaises(ValueError): vva.run(d)
    def test_virtual_staging_caps_confidence(self):
        r = vva.run(load("virtual-staging"))
        comp = [x for x in r["listings"] if x["mls_number"] == "C1"][0]
        self.assertEqual(comp["status"], "invalid")
        self.assertTrue(any("virtual staging" in w for w in comp["warnings"]))
        d = load("virtual-staging"); d["listings"][1]["confidence"] = "moderate"
        comp = [x for x in vva.run(d)["listings"] if x["mls_number"] == "C1"][0]
        self.assertEqual(comp["status"], "provisional")
    def test_uncertain_rating_is_unknown_not_inferior(self):
        r = vva.run(load("uncertain-ratings"))
        s = r["listings"][0]
        self.assertEqual(s["rated_dimensions"], 1)
        self.assertIn("overall_visual_finish", s["unknown_dimensions"])
        self.assertEqual(s["status"], "provisional")
        self.assertLess(s["evidence_coverage_pct"], 70)
    def test_rating_needs_evidence_and_range(self):
        d = load("uncertain-ratings"); d["listings"][0]["rating_evidence"]["kitchen"] = ""
        self.assertEqual(vva.run(d)["listings"][0]["status"], "invalid")
        d = load("uncertain-ratings"); d["listings"][0]["ratings"]["kitchen"] = 6
        with self.assertRaises(ValueError): vva.run(d)
    def test_contradictory_description(self):
        r = vva.run(load("contradictory-description"))
        self.assertEqual(r["listings"][0]["status"], "invalid")
        d = load("contradictory-description"); d["listings"][0]["outstanding_verification_questions"] = ["Confirm renovation scope"]
        s = vva.run(d)["listings"][0]
        self.assertEqual(s["status"], "provisional")
        self.assertTrue(any("contradiction" in w for w in s["warnings"]))
    def test_historical_photos_only(self):
        d = load("evidence-present")
        d["listings"][0].update({"historical_photos_used": True, "confidence": "moderate"})
        self.assertEqual(vva.run(d)["listings"][0]["status"], "invalid")
        d["listings"][0]["current_condition_corroborated_by"] = "recent listing photos 2026-11"
        self.assertEqual(vva.run(d)["listings"][0]["status"], "ok")
    def test_no_valuation_premium_fields(self):
        d = load("evidence-present"); d["listings"][0]["premium_amount"] = 25000
        with self.assertRaises(ValueError): vva.run(d)

if __name__ == "__main__": unittest.main()
