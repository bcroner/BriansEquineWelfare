#!/usr/bin/env python3
"""BriansEquineWelfare checker. Standard library only.
  welfare.py                     everything
  welfare.py horse MASS_KG WITHERS_M WIDEST_M NOSE_TO_TAIL_M    stall size for your own horse
  welfare.py trip data/FILE.json"""
import datetime as dt, json, math, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def load(n):
    with open(n if os.path.exists(n) else os.path.join(ROOT, "data", n)) as f: return json.load(f)
S = load("standard.json"); C = load("config.json"); G = 9.81
v = lambda sec, k: S[sec][k][0]

def need(h, hay=True):
    return {"width": h["widest_m"]+v("space","width_add_m"), "length": h["nose_to_tail_m"]+v("space","length_add_m")+(v("space","haynet_add_m") if hay else 0), "height": h["withers_m"]+v("space","height_add_m")}

def stall_width(d): return d.get("stall_width") or (d["width"]-d["divider"]*(d["stalls"]-1))/d["stalls"]

def check_stall(d, h=None):
    n = need(h or S["horse"], d.get("hay_in_stall", True)); have = {"width": stall_width(d), "length": d["length"], "height": d["height"]}
    bad = [f"{k} {have[k]:.2f} m, needs {n[k]:.2f} m" for k in n if have[k] is not None and have[k] < n[k]-1e-9]
    if "ramp_length" in d:
        a = ramp_deg(d)
        if a > v("space","ramp_max_deg"): bad.append(f"ramp {a:.0f} deg")
    return bad

def ramp_deg(d): return math.degrees(math.asin(d["floor_height"]/d["ramp_length"]))

def ventilation(mass, n=1):
    q = v("air","vent_L_s_per_500kg")*mass/500*n; heat = v("air","sensible_heat_W_per_500kg")*mass/500*n; co2 = v("air","co2_m3_h_per_500kg")*mass/500*n
    rise = heat/(1.2*1005*q/1000)
    return {"m3_h": q*3.6, "eu_min_m3_h": 60*mass*n*G/1000, "rise_c": rise, "max_outside_c": v("air","max_inside_c")-rise, "co2_rise_ppm": co2/(q*3.6)*1e6, "fan_W": q/1000*60/0.3}

def partition(p, mass):
    F = mass*G*p["dynamic_factor"]*p["horses_leaning"]/p["rails"]; M = F*p["span_m"]/4*1000
    D, d = p["od_mm"], p["od_mm"]-2*p["wall_mm"]; Z = math.pi*(D**4-d**4)/(32*D); s = M/Z
    return {"load_per_rail_N": F, "stress_MPa": s, "safety": p["yield_MPa"]/s}

def hours(d):
    if "hours" in d: return d["hours"]
    drive = d["miles"]/d["mph"]; stops = max(0, math.ceil(drive/v("journey","water_interval_h"))-1)
    return drive + stops*v("journey","stop_min")/60

def check_trip(t):
    bad = []; run = rides = 0; since = None; day0 = dt.date.fromisoformat(t["start"]); log = []
    if t["horses"] < S["min_horses"][0]: bad.append("a horse must not travel alone")
    for i, d in enumerate(t["days"]):
        date = day0+dt.timedelta(i); k = d["type"]; at = f"{date} {d['what']}"; hr = hours(d) if k in ("haul","flight") else 0; log.append((date, k, d["what"], d.get("miles"), hr))
        if k in ("haul","flight"):
            cap = v("journey", "haul_day_max_h" if k=="haul" else "flight_day_max_h")
            if hr > cap: bad.append(f"{at}: {hr:.1f} h confined, limit {cap}")
            if d["water_every_h"] > v("journey","water_interval_h"): bad.append(f"{at}: water every {d['water_every_h']} h, limit {v('journey','water_interval_h')}")
            run += 1; rides = 0
            if run > v("journey","consecutive_haul_days"): bad.append(f"{at}: haul day {run} without a rest day")
            if k == "flight" or run > 1 or hr > 4: since = i
        else:
            if k == "ride":
                for x in d["loads"]:
                    cap = v("riding","load_fraction")*x["mass_kg"]
                    if x["kg"] > cap: bad.append(f"{at}: {x['horse']} carries {x['kg']} kg, limit {cap:.0f}")
                if d["miles"] > v("riding","miles_per_day"): bad.append(f"{at}: {d['miles']} miles")
                rides += 1
                if rides > v("riding","consecutive_ride_days"): bad.append(f"{at}: ride day {rides} without rest")
                if since is not None and (i-since-1)*24 < v("journey","rest_h_before_ride_after_long_haul"): bad.append(f"{at}: only {(i-since-1)*24} h rest after long travel")
            else: rides = 0
            run = 0
        for w in t["windows"]:
            if (w.get("days") == k or (w.get("match") and w["match"] in d["what"])) and not w["from"] <= str(date) <= w["to"]: bad.append(f"{at}: outside window '{w['what']}'")
    for p in t["papers"]:
        hit = [x[0] for x in log if x[2] == p["needed_to"]]; end = dt.date.fromisoformat(p["issued"])+dt.timedelta(p["valid_days"])
        if not hit: bad.append(f"{p['what']}: border day not found in plan")
        elif not dt.date.fromisoformat(p["issued"]) <= hit[-1] <= end: bad.append(f"{p['what']}: needed {hit[-1]}, valid {p['issued']} to {end}")
    return bad, log

def pack_horses(riders, nights, camp_kg, feed_kg_day, mass=500, saddle=15):
    """Smallest number of pack horses that can carry the camp and the feed; None if it never works."""
    each = v("riding","pack_fraction")*mass-saddle
    return next((n for n in range(21) if n*each >= camp_kg+(riders+n)*nights*feed_kg_day), None)

def trailers(n):
    """Two horses to a trailer; an odd horse joins a pair in a three-horse trailer, never alone."""
    return max(1, n//2)

def pairs(n):
    """The price is per pair of horses; an odd horse counts as a pair."""
    return math.ceil(n/2)

def budget(d, n=None, riders=None):
    """Costs for n horses. Horses themselves are never included."""
    n = n or len(C["horses"]); riders = riders if riders is not None else sum(h.get("rider_kg") is not None for h in C["horses"])
    t = load("trip-alaska-road.json"); days = len(t["days"]); miles = sum(x["miles"] for x in t["days"] if x["type"]=="haul")
    k = {"horse": n, "rider": riders, "trailer": trailers(n), "group": 1, "trailer-day": trailers(n)*days, "horse-day": n*days, "horse-night": n*(days-1), "trailer-gallon": trailers(n)*miles/10}
    rows = [(q*k[per]*p, life) for _,_,q,p,life,per in d["items"]]; sub = sum(c for c,_ in rows); up = sub*(1+d["sales_tax"])
    m = {a: k[per]*p for a,per,p in d["monthly"]}; m["Replacement reserve"] = sum(c/l for c,l in rows)*(1+d["sales_tax"])/12
    ceiling = d["ceiling_usd"]*pairs(n); left = ceiling*d["monthly_fraction"]-sum(m.values()); trip = sum(k[per]*p for _,per,p in d["alaska_trip_costs"])
    return {"ceiling": ceiling, "subtotal": sub, "tax": up-sub, "total": up, "margin": ceiling-up, "monthly": m, "travel_fund": left, "alaska": trip, "months": trip/left if left > 0 else math.inf}

def show(name, bad): print(f"  {'PASS' if not bad else 'FAIL'}  {name}"); [print("          "+b) for b in bad[:6]]; return bool(bad)

def main(a):
    if a[:1] == ["horse"]:
        h = dict(zip(("mass_kg","withers_m","widest_m","nose_to_tail_m"), map(float, a[1:5]))); n = need(h)
        print("Your horse needs, with hay in the stall: " + ", ".join(f"{k} {x:.2f} m ({x/0.3048:.1f} ft)" for k,x in n.items())); print(f"Carry at most {h['mass_kg']*.2:.0f} kg including rider, tack and gear"); return 0
    if a[:1] == ["trip"]: t = load(a[1]); return int(show(t["name"], check_trip(t)[0]))
    D = load("designs.json"); fail = False; n = need(S["horse"])
    print("STALLS for the reference horse:", {k: round(x,2) for k,x in n.items()})
    for k in ("L2","A2"): fail |= show(f"{D[k]['name']}: {stall_width(D[k]):.2f} m per horse, ramp {ramp_deg(D[k]):.0f} deg", check_stall(D[k]))
    print(" on the market, for comparison:"); [show(k, check_stall(d)) for k,d in D["market"].items()]
    print("YOUR HORSES, from data/config.json")
    for h in C["horses"]:
        n = need(h); print(f"  {h['name']}: needs {n['width']:.2f} x {n['length']:.2f} x {n['height']:.2f} m; carries at most {v('riding','load_fraction')*h['mass_kg']:.0f} kg")
        for k in ("L2","A2"): fail |= show(f"{h['name']} in BEW-{k}", check_stall(D[k], h))
    x = ventilation(500, 2); print("VENTILATION, two horses:", {k: round(y,1) for k,y in x.items()})
    p = partition(D["partition"], 500); print("PARTITION:", {k: round(y,1) for k,y in p.items()}); fail |= p["safety"] < 1.5
    print("TRIPS")
    for f, ok in (("trip-alaska-road.json",1),("trip-ocean-air.json",1),("trip-alaska-ferry.json",0)):
        t = load(f); bad, log = check_trip(t); show(f"{t['name']}: {log[0][0]} to {log[-1][0]}, {len(log)} days, {sum(l[3] or 0 for l in log if l[1]=='haul')} haul miles, {sum(l[4] for l in log):.0f} h confined", bad); fail |= bool(bad) == bool(ok)
    print("PACK HORSES for 2 riders, 3 nights, 30 kg camp: 5 kg feed a day:", pack_horses(2,3,30,5), "; 10 kg:", pack_horses(2,3,30,10))
    b = budget(load("tier-10k.json")); print(f"TIER $10.0K for {len(C['horses'])} horses, not including the horses"); [print(f"  {k}: {y:,.2f}") for k,y in b.items() if k != "monthly"]; [print(f"    {k}: {y:,.2f}") for k,y in b["monthly"].items()]; fail |= b["margin"] < 0 or b["travel_fund"] < 0
    print("  by herd size, everyone riding:"); [print(f"    {n} horses: ceiling {y['ceiling']:,}, upfront {y['total']:,.0f}, monthly limit {y['ceiling']/3:,.0f}, monthly keep {sum(y['monthly'].values()):,.0f}") for n in (2,3,4,6,8) for y in [budget(load("tier-10k.json"), n, n)]]
    for k, t in load("tiers.json").items():
        if k[0] != "_": s = sum(y for _,y in t["lines"]); print(f"{k}: allocated {s:,}"); fail |= s != t["ceiling"]
    return int(fail)
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
