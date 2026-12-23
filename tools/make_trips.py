#!/usr/bin/env python3
"""Write the sample trips in data/ from data/config.json. Road miles are approximate: confirm on a map before use."""
import datetime as dt, json, math, os
D = os.path.join(os.path.dirname(__file__), "..", "data")
road = [("Sumas WA to Cache Creek BC",175),("Cache Creek to Quesnel",201),("Quesnel to Chetwynd",263),("Chetwynd to Fort St. John",81),("Fort St. John to Fort Nelson",236),("Fort Nelson to Muncho Lake",150),("Muncho Lake to Watson Lake",165),("Watson Lake to Whitehorse",272),("Whitehorse to Beaver Creek",281),("Beaver Creek to Tok AK",112),("Tok to Glennallen",139),("Glennallen to Palmer",145)]
def haul(n, m): return {"type":"haul","what":n,"miles":m,"mph":42,"water_every_h":4}
def rests(h):
    out = []
    for i, x in enumerate(h):
        if i and i % 3 == 0: out.append({"type":"rest","what":"Full day loose in a paddock"})
        out.append(x)
    return out
DAY_MILES = 270  # about 6.5 h of driving plus one stop
rev = lambda s: " to ".join(reversed([p.strip() for p in s.split(" to ")]))
R = lambda w: {"type":"rest","what":w}

def join(home):
    """Home to the border, split into road days of equal length."""
    m = home["miles_to_border"]; n = math.ceil(m/DAY_MILES)
    if not n: return []
    pts = [home["name"]]+[f"stop {i} on the way north" for i in range(1, n)]+["Sumas WA"]
    return [(f"{a} to {b}", round(m/n)) for a, b in zip(pts, pts[1:])]

def build(cfg):
    H = cfg["horses"]; n = len(H); to_border = join(cfg["home"]); legs = to_border+road
    loads = [{"horse":h["name"],"mass_kg":h["mass_kg"],"kg":h["rider_kg"]+cfg["tack_kg"]+cfg["gear_kg"]} for h in H if h.get("rider_kg") is not None]
    ride = lambda w, m: {"type":"ride","what":w,"miles":m,"loads":loads}
    out = rests([haul(*r) for r in legs+[("Palmer to Hope",130)]])
    back = rests([haul(rev(a), m) for a, m in [("Palmer to Cooper Landing",142)]+legs[::-1]])
    mid = [R("Recover at Hope; daily temperature checks")]*3+[ride("Resurrection Pass Trail from Hope, out and back",10), ride("Resurrection Pass Trail from Hope, out and back",12),
      haul("Hope to Cooper Landing",50), ride("Resurrection Pass Trail from the south end, out and back",10), R("Fish the Russian River; horses graze"), R("Fish the Russian River; horses graze")]
    start = dt.date.fromisoformat(cfg["first_ride"])-dt.timedelta(len(out)+3); leave = start+dt.timedelta(len(out)+len(mid)); ago = lambda d, k: str(d-dt.timedelta(k))
    windows = [{"what":"Trail open to horses","from":"2027-07-01","to":"2028-03-31","days":"ride"},{"what":"Sockeye may be kept, Russian River","from":"2027-06-11","to":"2027-08-20","match":"Fish"}]
    papers = [{"what":"Health certificate out","issued":ago(start,4),"valid_days":30,"needed_to":"Beaver Creek to Tok AK"},{"what":"Health certificate home (new exam in Alaska)","issued":ago(leave,2),"valid_days":30,"needed_to":"Cache Creek BC to Sumas WA"},{"what":"Coggins test","issued":ago(start,17),"valid_days":180,"needed_to":"Cache Creek BC to Sumas WA"}]
    trip = lambda name, start, days, **k: {"name":name,"start":str(start),"horses":n,"papers":[],"windows":[],"days":days, **k}
    return {
     "trip-alaska-road.json": trip("Alaska salmon ride by road from "+cfg["home"]["name"], start, out+mid+back, papers=papers, windows=windows),
     "trip-alaska-ferry.json": trip("Alaska by ferry from Bellingham (rejected)", "2027-06-25", [{"type":"haul","what":"On the ferry car deck, day %d"%i,"hours":24,"water_every_h":8} for i in (1,2,3)]),
     "trip-ocean-air.json": trip("Ocean crossing by air (template)", "2027-05-03", [haul("Home to airport stable",150),R("Rest and vet check at airport stable"),{"type":"flight","what":"Load, fly, unload, clear the airport","hours":16,"water_every_h":4}]+[R("Arrival stable or quarantine")]*3+[ride("First easy ride",6)])}

if __name__ == "__main__":
    for f, t in build(json.load(open(f"{D}/config.json"))).items(): json.dump(t, open(f"{D}/{f}","w"), indent=1)
