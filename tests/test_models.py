import sys
import unittest
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from common import DATA, CUTOFF, read_rows
from demand_response_scenario import simulate, POLICIES
from scoring import ranked, top_group, COMPANY_WEIGHTS, GRID_WEIGHTS


def row(h, load=80, price=30, target=300):
    return dict(
        hour=h,
        base_it_load_mw=load,
        grid_price_usd_mwh=price,
        grid_target_facility_mw=target,
        carbon_intensity_kg_mwh=400,
    )


class DemandTests(unittest.TestCase):
    def test_zero_flex_equal_baseline_bill_and_work(self):
        _, s = simulate("Baseline")
        self.assertAlmostEqual(s["baseline_bill_usd"], s["bill_including_catchup_usd"])
        self.assertEqual(s["new_deferred_it_mwh"], 0)
        self.assertAlmostEqual(s["arrivals_it_mwh"], s["completed_it_mwh"])

    def test_price_changes_decision_when_target_slack(self):
        rows = [row(0, price=120), row(1, price=20)]
        low, ls = simulate("custom", {"flexible_share": 0.2, "price_trigger": 80}, rows)
        high, hs = simulate("custom", {"flexible_share": 0.2, "price_trigger": 999999}, rows)
        self.assertGreater(low[0]["new_deferred_it_mwh"], 0)
        self.assertEqual(high[0]["new_deferred_it_mwh"], 0)
        self.assertGreater(
            ls["electricity_bill_difference_usd"], hs["electricity_bill_difference_usd"]
        )

    def test_price_threshold_changes_deferral(self):
        for name in ["Moderate", "High"]:
            p = dict(POLICIES[name])
            p["price_trigger"] = -1
            low, _ = simulate(name, p)
            p["price_trigger"] = 999999
            high, _ = simulate(name, p)
            self.assertNotEqual(
                [x["new_deferred_it_mwh"] for x in low], [x["new_deferred_it_mwh"] for x in high]
            )

    def test_hourly_work_conservation(self):
        for name in POLICIES:
            trace, s = simulate(name)
            self.assertLess(max(abs(t["work_conservation_residual_mwh"]) for t in trace), 1e-8)
            self.assertLess(abs(s["work_conservation_residual_mwh"]), 1e-8)

    def test_default_completion_and_catchup(self):
        for name in ["Moderate", "High"]:
            trace, s = simulate(name)
            self.assertTrue(s["same_completed_work_as_baseline"])
            self.assertAlmostEqual(s["new_deferred_it_mwh"], s["caught_up_it_mwh"])
            self.assertEqual(
                s["expired_it_mwh"] + s["terminal_backlog_it_mwh"] + s["shed_it_mwh"], 0
            )

    def test_tail_is_billed(self):
        rows = [row(0, price=120)]
        t, s = simulate(
            "custom",
            {"flexible_share": 0.2, "price_trigger": 80},
            rows,
            {"deadline_hours": 1, "tail_hours": 1},
        )
        self.assertGreater(t[-1]["electricity_cost_usd"], 0)
        self.assertAlmostEqual(s["electricity_bill_difference_usd"], 0)

    def test_incomplete_horizon_visible(self):
        _, s = simulate(
            "custom",
            {"flexible_share": 0.2, "price_trigger": 80},
            [row(0, price=120)],
            {"tail_hours": 0},
        )
        self.assertGreater(s["terminal_backlog_it_mwh"], 0)
        self.assertFalse(s["same_completed_work_as_baseline"])
        self.assertAlmostEqual(s["work_conservation_residual_mwh"], 0)

    def test_capacity_shortfall_visible_and_conserved(self):
        t, s = simulate("High", config={"it_capacity_mw": 70})
        self.assertGreater(s["expired_it_mwh"] + s["shed_it_mwh"], 0)
        self.assertTrue(all(x["completed_it_mwh"] <= 70 + 1e-8 for x in t))
        self.assertAlmostEqual(s["work_conservation_residual_mwh"], 0)

    def test_deadline_expiry_records_unfinished_work(self):
        rows = [row(0, load=100, price=120), row(1, load=100, price=120)]
        _, s = simulate(
            "custom",
            {"flexible_share": 0.9, "price_trigger": 80},
            rows,
            {"deadline_hours": 1, "tail_hours": 1, "it_capacity_mw": 20},
        )
        self.assertGreater(s["expired_it_mwh"], 0)
        self.assertGreater(s["uncompleted_work_pct"], 0)

    def test_equal_work_energy_conserved_fixed_pue(self):
        for name in POLICIES:
            t, s = simulate(name)
            self.assertAlmostEqual(sum(x["facility_mw"] for x in t), s["arrivals_it_mwh"] * 1.22)

    def test_missing_negative_or_gapped_data_rejected(self):
        for key, value in [
            ("grid_price_usd_mwh", float("nan")),
            ("base_it_load_mw", -1),
            ("hour", 4),
        ]:
            r = row(0)
            r[key] = value
            with self.assertRaises(ValueError):
                simulate("Baseline", rows=[r])

    def test_cost_sensitivity_is_economic(self):
        _, base = simulate("Moderate")
        _, cost = simulate(
            "Moderate", config={"control_cost_usd": 100, "delay_cost_usd_per_it_mwh_hour": 1}
        )
        self.assertAlmostEqual(
            base["assumed_net_benefit_usd"] - cost["assumed_net_benefit_usd"],
            100 + cost["delay_it_mwh_hours"],
        )


class RankAndSourceTests(unittest.TestCase):
    def test_boundary_tie_includes_all(self):
        rows = read_rows(DATA / "company_readthrough.csv")
        r = ranked(rows, COMPANY_WEIGHTS["equal_weight"], "company")
        self.assertEqual(
            top_group(r), ["Delta Electronics", "Eaton", "Schneider Electric", "Vertiv"]
        )
        self.assertEqual([x["rank"] for x in r if x["name"] != "ABB"], [1, 2, 2, 2])

    def test_order_invariance(self):
        rows = read_rows(DATA / "company_readthrough.csv")
        original = ranked(rows, COMPANY_WEIGHTS["equal_weight"], "company")
        random.Random(42).shuffle(rows)
        self.assertEqual(original, ranked(rows, COMPANY_WEIGHTS["equal_weight"], "company"))

    def test_reasonable_input_can_change_ranking(self):
        rows = read_rows(DATA / "regional_grid_scenarios.csv")
        base = top_group(ranked(rows, GRID_WEIGHTS["baseline"], "grid"))
        for r in rows:
            if r["market"] == "PJM":
                r["ai_dc_increment_gw_2030"] = 18.75
            if r["market"] == "CAISO":
                r["ai_dc_increment_gw_2030"] = 7.5
        changed = top_group(ranked(rows, GRID_WEIGHTS["baseline"], "grid"))
        self.assertNotEqual(base, changed)

    def test_source_cutoff_and_missing_provenance_are_explicit(self):
        reg = read_rows(ROOT / "evidence/source_admissibility.csv")
        for r in reg:
            if r["admitted_as_verified_fact"] == "True":
                self.assertTrue(r["publication_date"])
                self.assertLessEqual(r["publication_date"], CUTOFF)
            else:
                self.assertTrue(r["limitation"])

    def test_microsoft_geography(self):
        ms = next(
            r for r in read_rows(DATA / "scenario_assumptions.csv") if r["source"] == "Microsoft"
        )
        self.assertEqual(ms["geography"], "Global")
        self.assertIn("more than half", ms["notes"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
