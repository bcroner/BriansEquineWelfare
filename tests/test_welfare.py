import copy, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import make_trips, welfare as w
class T(unittest.TestCase):
    def setUp(self): self.t = w.load("trip-alaska-road.json")
    def has(self, t, word): self.assertTrue(any(word in b for b in w.check_trip(t)[0]), word)
    def test_our_stalls_pass(self):
        for k in ("L2","A2"): self.assertEqual(w.check_stall(w.load("designs.json")[k]), [])
    def test_three_abreast_air_stall_fails(self): self.assertTrue(w.check_stall(w.load("designs.json")["market"]["Air stall, three horses (economy)"]))
    def test_small_horse_fits_common_trailer(self):
        h = {"mass_kg":430,"withers_m":1.50,"widest_m":0.58,"nose_to_tail_m":2.2}
        self.assertEqual(w.check_stall(w.load("designs.json")["market"]["Typical 2026 two-horse trailer (6 ft 9 in x 7 ft 6 in)"], h), [])
    def test_good_trips(self):
        for f in ("trip-alaska-road.json","trip-ocean-air.json"): self.assertEqual(w.check_trip(w.load(f))[0], [])
    def test_ferry_fails(self): self.assertTrue(w.check_trip(w.load("trip-alaska-ferry.json"))[0])
    def test_alone_fails(self): self.t["horses"] = 1; self.has(self.t, "alone")
    def test_early_ride_is_outside_window(self): self.t["start"] = "2027-05-20"; self.has(self.t, "outside window")
    def test_overload_fails(self): next(d for d in self.t["days"] if d["type"]=="ride")["loads"][0]["kg"] = 117; self.has(self.t, "limit 100")
    def test_no_rest_before_ride_fails(self):
        del self.t["days"][17:20]; self.has(self.t, "rest after long travel")
    def test_expired_paper_fails(self): self.t["papers"][0]["issued"] = "2027-05-20"; self.has(self.t, "Health certificate out")
    def test_missing_rest_day_fails(self): self.t["days"] = [d for d in self.t["days"] if d["type"]!="rest"]; self.has(self.t, "without a rest day")
    def test_tier_one_budget(self): b = w.budget(w.load("tier-10k.json")); self.assertGreaterEqual(b["margin"], 0); self.assertGreater(b["travel_fund"], 0)
    def test_other_homes_pass(self):
        for m in (110, 1300, 2500):
            c = copy.deepcopy(w.C); c["home"] = {"name":"Elsewhere","miles_to_border":m}; t = make_trips.build(c)["trip-alaska-road.json"]
            self.assertEqual(w.check_trip(t)[0], []); self.assertEqual(next(l[0] for l in w.check_trip(t)[1] if l[1]=="ride").isoformat(), c["first_ride"])
    def test_configured_herd_reaches_trip(self):
        c = copy.deepcopy(w.C); c["horses"].append(dict(c["horses"][0], name="Small", mass_kg=350)); t = make_trips.build(c)["trip-alaska-road.json"]
        self.assertEqual(t["horses"], 3); self.has(t, "Small carries")
    def test_single_horse_config_fails(self):
        c = copy.deepcopy(w.C); c["horses"].pop(); self.has(make_trips.build(c)["trip-alaska-road.json"], "alone")
    def test_costs_scale_with_herd(self):
        d = w.load("tier-10k.json"); self.assertGreater(w.budget(d,4,4)["total"], w.budget(d,2,2)["total"])
    def test_price_is_per_pair(self):
        d = w.load("tier-10k.json"); self.assertEqual([w.budget(d,n,n)["ceiling"] for n in (2,3,4,5)], [10000,20000,20000,30000])
        for n in range(2,21): b = w.budget(d,n,n); self.assertGreaterEqual(b["margin"], 0); self.assertGreater(b["travel_fund"], 0)
    def test_upper_tiers_sum(self):
        for k, t in w.load("tiers.json").items():
            if k[0] != "_": self.assertEqual(sum(y for _,y in t["lines"]), t["ceiling"])
if __name__ == "__main__": unittest.main()
