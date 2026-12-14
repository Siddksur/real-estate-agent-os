import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import normalize_listings as norm
import deduplicate_transactions as dedup
import score_comparables as score
import market_stats as stats
import reconcile_valuation as val
import compare_snapshots as snap

class Helpers(unittest.TestCase):
    def test_normalize_conflicts_and_groups(self):
        a={"mls_number":"a","property_id":"P1","status":"active"}
        b={**a,"mls_number":"b"}
        result=norm.run([a,a,b,{**b,"status":"sold"}])
        self.assertEqual(len(result["rows"]),1)
        self.assertEqual(result["property_groups"],{"P1":["A"]})
        self.assertEqual(len(result["issues"]),1)
    def test_invalid_price(self):
        with self.assertRaises(ValueError):
            norm.run([{"mls_number":"a","property_id":"P1","status":"active","asking_price":0}])
    def test_dedup_and_repeat_sale(self):
        a={"mls_number":"A","property_id":"P1","status":"sold","sold_date":"2026-01-01","sold_price":800000,"transaction_id":"T1"}
        b={**a,"mls_number":"B"}
        c={**a,"mls_number":"C","transaction_id":"T2","sold_date":"2026-08-01"}
        d={**a,"status":"conditional"}
        r=dedup.run([a,b,c,d])
        self.assertEqual(len(r["transactions"]),2)
        self.assertEqual(len(r["excluded"]),1)
        self.assertEqual(r["transactions"][0]["mls_numbers"],["A","B"])
    def test_ambiguous_transaction(self):
        a={"mls_number":"A","property_id":"P1","status":"sold","sold_date":"2026-01-01","sold_price":800000}
        b={**a,"mls_number":"B","sold_price":810000}
        self.assertFalse(dedup.run([a,b])["transactions"])
        r=dedup.run([a,{**a,"mls_number":"B"}])
        self.assertTrue(r["transactions"][0]["requires_review"])
    def test_scores(self):
        ratings={k:1 for k in score.WEIGHTS["condo"]}
        result=score.run({"kind":"condo","comparables":[{"id":"A","ratings":ratings},{"id":"B","ratings":{"building":1}},{"id":"C","ratings":ratings,"excluded_reason":"wrong tenure"}]})
        rows={r["id"]:r for r in result["comparables"]}
        self.assertEqual(rows["A"]["score"],100)
        self.assertEqual(rows["B"]["tier"],"insufficient coverage")
        self.assertEqual(rows["C"]["tier"],"excluded")
    def test_bad_rating(self):
        with self.assertRaises(ValueError):
            score.run({"kind":"condo","comparables":[{"id":"A","ratings":{"building":1.2}}]})
    def data(self):
        return {"as_of":"2026-12-01","period_start":"2026-09-01","period_end":"2026-11-30","months":3,
                "complete":{"sold":True,"active":True,"new":True},
                "sold":[{"transaction_id":"T1","sold_date":"2026-11-05","sold_price":900000,"original_list_price":1000000,"final_list_price":900000,"interior_sqft":1000,"interior_sqft_exact":True,"dom":18}],
                "active":[{"property_id":"P1"},{"property_id":"P1"},{"property_id":"P2"}],
                "new":[{"mls_number":"N1","listing_date":"2026-11-01"},{"mls_number":"N2","listing_date":"2026-11-02"}]}
    def test_metrics(self):
        r=stats.run(self.data())
        self.assertEqual(r["months_of_inventory"],6)
        self.assertEqual(r["sales_to_new_listings_pct"],50)
        self.assertEqual(r["sold_ppsf_exact_only"]["median"],900)
        self.assertEqual(r["original_sale_to_list_pct"]["mean"],90)
    def test_missing_and_partial(self):
        d=self.data()
        d["complete"]["active"]=False
        d["sold"][0]["interior_sqft_exact"]=False
        r=stats.run(d)
        self.assertIsNone(r["months_of_inventory"])
        self.assertIsNone(r["sold_ppsf_exact_only"]["mean"])
        d["sold"]=[]
        self.assertIsNone(stats.run(d)["months_of_inventory"])
    def test_duplicate_sales(self):
        d=self.data(); d["sold"]*=2
        with self.assertRaises(ValueError): stats.run(d)
    def test_outside_period(self):
        d=self.data(); d["sold"][0]["sold_date"]="2025-01-01"
        with self.assertRaises(ValueError): stats.run(d)
    def test_reconciliation(self):
        d={"comparables":[{"id":"A","eligible":True,"weight":1,"sold_price":900000,"adjustments":[{"amount":-10000,"evidence":"source"}]},{"id":"B","eligible":True,"weight":1,"sold_price":910000,"adjustments":[]},{"id":"C","eligible":True,"weight":1,"sold_price":800000,"adjustments":[{"amount":None}]}]}
        r=val.run(d)
        self.assertEqual(r["weighted_mean"],900000)
        self.assertEqual(len(r["excluded"]),1)
        self.assertEqual(r["leave_one_out_weighted_mean"]["min"],890000)
    def test_no_adjustment_evidence(self):
        with self.assertRaises(ValueError):
            val.run({"comparables":[{"id":"A","eligible":True,"weight":1,"sold_price":900000,"adjustments":[{"amount":-10000,"evidence":""}]}]})
    def data_snap(self):
        return {"previous":{"scope_id":"S","as_of":"2026-11-01T10:00:00-05:00","complete":True,"listings":[{"mls_number":"A","property_id":"P","status":"active","asking_price":900000}]},"current":{"scope_id":"S","as_of":"2026-11-02T10:00:00-05:00","complete":True,"listings":[{"mls_number":"B","property_id":"P","status":"active","asking_price":890000}]}}
    def test_relist_and_disappearance(self):
        d=self.data_snap(); r=snap.run(d)
        self.assertEqual(r,snap.run(d))
        self.assertIn("possible_relist_or_parallel_listing",{e["kind"] for e in r["events"]})
        self.assertIn("no_longer_observed_verify_history",{e["kind"] for e in r["events"]})
        d["current"]["complete"]=False
        self.assertNotIn("no_longer_observed_verify_history",{e["kind"] for e in snap.run(d)["events"]})
    def test_changed_scope(self):
        d=self.data_snap(); d["current"]["scope_id"]="other"
        with self.assertRaises(ValueError): snap.run(d)
    def test_price_change(self):
        d=self.data_snap(); d["current"]["listings"][0]["mls_number"]="A"
        r=snap.run(d)
        self.assertEqual(r["events"][0]["kind"],"asking_price_changed")

if __name__=="__main__": unittest.main()
