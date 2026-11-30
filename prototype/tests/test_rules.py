import sys, os, unittest, copy
from datetime import datetime
import yaml
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import verify

HERE = os.path.dirname(__file__)
RULES = yaml.safe_load(open(os.path.join(HERE, "..", "rules.yaml"), encoding="utf-8"))
NOW = datetime(2026, 11, 27, 12, 0, 0)


def load(name):
    return yaml.safe_load(open(os.path.join(HERE, "..", "records", name + ".yaml"), encoding="utf-8"))


def run(rec, now=NOW):
    rep = verify.verify(RULES, rec, now)
    return rep, {r["id"]: r for r in rep["rules"]}


class T(unittest.TestCase):
    def test_compliant_has_no_controlling_response(self):
        rep, _ = run(load("compliant"))
        self.assertFalse(rep["summary"]["critical_non_conformity"])
        self.assertIsNone(rep["summary"]["controlling_response"])

    def test_hor_two_tier(self):
        rec = load("compliant"); rec["hor_90"] = 0.021
        _, r = run(rec)
        self.assertEqual(r["R4a"]["result"], "open")           # alert
        self.assertEqual(r["R4b"]["result"], "not_triggered")  # not critical
        rec["hor_90"] = 0.005
        rep, r = run(rec)
        self.assertEqual(r["R4b"]["result"], "open")
        self.assertTrue(rep["summary"]["critical_non_conformity"])

    def test_incomplete_iep_is_advisory_only(self):     # rule R10 is [F]
        rec = load("compliant"); rec["iep_components"] = 5
        rep, r = run(rec)
        self.assertFalse(rep["summary"]["critical_non_conformity"])
        self.assertIn("R10", [a["rule"] for a in rep["summary"]["advisory_F"]])

    def test_deployment_without_aia(self):              # rules R3b-1 (B) and R3b-2 (M)
        rec = load("compliant"); rec["aia_done"] = False
        rep, r = run(rec)
        self.assertEqual(r["R3b-1"]["status"], "B")
        self.assertEqual(r["R3b-1"]["result"], "open")
        self.assertEqual(r["R3b-2"]["status"], "M")
        self.assertTrue(rep["summary"]["critical_non_conformity"])

    def test_missing_evidence_is_undetermined_not_pass(self):
        rep, r = run(load("incomplete"))
        self.assertEqual(r["R6"]["result"], "undetermined")
        self.assertIn("psi", rep["evidence_gaps"])

    def test_missing_completion_evidence_is_open(self):
        _, r = run(load("scenario_A"))
        self.assertEqual(r["R5a"]["result"], "open")

    def test_binding_rule_cannot_be_defeated(self):
        _, r = run(load("defeater_test"))
        self.assertNotEqual(r["R9a"]["result"], "defeated")
        self.assertEqual(r["R9a"]["result"], "open")

    def test_unapproved_justification_rejected(self):
        _, r = run(load("defeater_test"))
        self.assertEqual(r["R2"]["result"], "violation")

    def test_approved_justification_defeats_methodological_rule(self):
        _, r = run(load("defeater_test"))
        self.assertEqual(r["R4a"]["result"], "defeated")

    def test_unfiled_justification_rejected(self):
        rec = load("defeater_test")
        rec["justifications"]["R4a"]["filed_on_sinapses"] = False
        _, r = run(rec)
        self.assertEqual(r["R4a"]["result"], "open")

    def test_art42_72h_deadline(self):
        rec = load("scenario_A")
        _, r = run(rec, datetime(2026, 11, 23, 9, 0))        # before due
        self.assertEqual(r["R8"]["consequences"][0]["state"], "open")
        _, r = run(rec, datetime(2026, 11, 23, 11, 0))       # after due
        self.assertEqual(r["R8"]["consequences"][0]["state"], "overdue")
        rec["adverse_event_reported_at"] = "2026-11-22T10:00:00"
        _, r = run(rec)
        self.assertEqual(r["R8"]["consequences"][0]["state"], "satisfied")
        rec["adverse_event_reported_at"] = "2026-11-25T10:00:00"
        _, r = run(rec)
        self.assertEqual(r["R8"]["consequences"][0]["state"], "satisfied_late")

    def test_F_rules_are_advisory(self):
        rep, r = run(load("scenario_A"))
        self.assertEqual(r["R3c"]["result"], "violation")
        self.assertNotEqual(rep["summary"]["controlling_response"]["rule"], "R3c")
        self.assertIn("R3c", [a["rule"] for a in rep["summary"]["advisory_F"]])

    def test_excessive_risk_forbidden_and_discontinued(self):
        rec = {"risk": "excessive", "stage": "production", "in_use": True}
        rep, r = run(rec)
        self.assertEqual(r["R1"]["result"], "violation")
        self.assertEqual(rep["summary"]["controlling_response"]["action"], "discontinue")

    def test_unconfirmed_bias_irremovable_leads_to_cancellation(self):
        rec = load("compliant"); rec.update(bias_confirmed=True, bias_removable=False)
        rep, r = run(rec)
        self.assertEqual(r["R5c"]["result"], "open")
        self.assertEqual(rep["summary"]["controlling_response"]["action"], "discontinue")

    def test_deadline_override_by_cniaj(self):
        rec = load("compliant"); rec.update(dir=0.7, breach_open_days=40, cniaj_deadline_days=60)
        _, r = run(rec)
        self.assertEqual(r["R5d"]["result"], "not_triggered")
        rec["cniaj_deadline_days"] = 30
        _, r = run(rec)
        self.assertEqual(r["R5d"]["result"], "open")

    def test_ties_are_reported_together(self):
        rep, _ = run(load("scenario_A"))
        acts = {c["action"] for c in rep["summary"]["controlling_responses"]}
        self.assertTrue({"suspension_review", "suspend_domain"} <= acts)
        self.assertNotIn("critical_nc", acts)   # R10 is advisory, so Scenario A has no critical finding

    def test_unsafe_expression_rejected(self):
        with self.assertRaises(ValueError):
            verify.evaluate("__import__('os').system('x')", {})

    def test_every_rule_has_anchor_and_status(self):
        for r in RULES["rules"]:
            self.assertIn(r["status"], "BMF"); self.assertTrue(r["anchor"])
            if r["status"] == "B":
                self.assertFalse(r["defeasible"], r["id"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
