"""Independent expectations for the public worked example. No network or BI engine."""
import unittest
from decimal import Decimal
from defensibility_case import ENTITIES, answer, evidence, margin, rows, scenario_result

class DefensibilityTests(unittest.TestCase):
    def setUp(self):
        self.request = {"metric":"gross_margin_pct", "period":"2025-06-30", "scenario":"Actual", "scope":"All"}

    def test_baseline_reconciles_to_independently_known_ledger_totals(self):
        result = evidence()
        self.assertEqual(result["baseline"], {"revenue":"3050.00","cost":"1742.00","gross_profit":"1308.00","gross_margin_pct":"42.89"})
        north, south = result["breakdown"]["North"], result["breakdown"]["South"]
        self.assertEqual(Decimal(north["revenue"]) + Decimal(south["revenue"]), Decimal("3050"))
        self.assertEqual(Decimal(north["cost"]) + Decimal(south["cost"]), Decimal("1742"))
        self.assertEqual(answer(self.request, ENTITIES)["value"], "42.89")
        self.assertEqual(answer({**self.request,"scope":"North","metric":"revenue"}, {"North"})["value"], "1425.00")

    def test_sensitivity_and_unchanged_baseline(self):
        r = Decimal("3050"); c = Decimal("1742")
        result = scenario_result(r,c,5,2)
        self.assertEqual(result["revenue"], "3202.50")
        self.assertEqual(result["cost"], "1776.84")
        self.assertEqual(result["gross_profit"], "1425.66")
        self.assertEqual(result["gross_margin_pct"], "44.52")
        self.assertEqual(result["margin_delta_pp"], "1.63")
        self.assertEqual(scenario_result(r,c,0,0)["margin_delta_pp"], "0.00")
        self.assertEqual(r, Decimal("3050"))
        self.assertIsNone(margin(Decimal(0), c))

    def test_no_scope_leakage_or_fallback(self):
        self.assertEqual(answer(self.request, {"North"})["status"], "denied")
        self.assertEqual(answer({**self.request,"scope":"South"}, {"North"})["status"], "denied")
        self.assertEqual(answer({**self.request,"scope":"North"}, set())["status"], "denied")
        self.assertEqual(answer({**self.request,"metric":"net_income"}, ENTITIES)["status"], "unsupported")
        self.assertEqual(answer({**self.request,"period":"2025-06-01"}, ENTITIES)["status"], "unsupported")
        self.assertEqual(answer({**self.request,"period":"2025-07-31"}, ENTITIES)["status"], "unavailable")
        self.assertEqual(answer({**self.request,"scenario":"Forecast","period":"2024-06-30"}, ENTITIES)["status"], "unavailable")
        self.assertNotIn("value", answer(self.request, {"North"}))

    def test_incomplete_rows_and_zero_denominator(self):
        ledger = rows()
        reduced = [r for r in ledger if not (r["Date"]=="2025-06-30" and r["Entity"]=="North" and r["Scenario"]=="Actual" and r["AccountKey"]=="R001")]
        self.assertEqual(answer(self.request, ENTITIES, reduced)["status"], "unavailable")
        zero = [{**r,"Amount":"0"} if r["AccountKey"]=="R001" else r for r in ledger]
        self.assertEqual(answer(self.request, ENTITIES, zero)["status"], "unavailable")
        self.assertEqual(answer({**self.request,"metric":"revenue"}, ENTITIES, zero)["value"], "0.00")

if __name__ == "__main__":
    unittest.main()
