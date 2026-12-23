#!/usr/bin/env python3
"""Draw the equipment to scale from data/designs.json into docs/img/*.svg."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from welfare import load, S, stall_width, ROOT
D = load("designs.json"); H = S["horse"]
class Svg:
    def __init__(s, w, h, title):
        s.w, s.h = w, h; s.o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Helvetica,Arial,sans-serif" font-size="13" role="img"><title>{title}</title><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#333"/></marker></defs><rect width="{w}" height="{h}" fill="#fff"/>']; s.t(20, 28, title, size=17, bold=1)
    def r(s, x, y, w, h, fill="none", stroke="#222", sw=2, dash=""): s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-dasharray="{dash}"/>')
    def l(s, x1, y1, x2, y2, stroke="#222", sw=2, dash=""): s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-dasharray="{dash}"/>')
    def t(s, x, y, txt, anchor="start", size=13, bold=0, fill="#222", rot=0): s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{fill}"'+(' font-weight="bold"' if bold else '')+(f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else '')+f'>{txt}</text>')
    def e(s, cx, cy, rx, ry, fill): s.o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="#6b4a2b" stroke-width="1.5"/>')
    def dim(s, x1, y1, x2, y2, txt):
        s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#333" marker-start="url(#a)" marker-end="url(#a)"/>')
        if abs(y1-y2) < 1: s.t((x1+x2)/2, y1-6, txt, "middle")
        else: s.t(x1-7, (y1+y2)/2, txt, "middle", rot=-90)
    def save(s, n): open(os.path.join(ROOT, "docs", "img", n), "w").write("\n".join(s.o+["</svg>"]))
TAN, HAY, PAD, FLOOR = "#c9a27a", "#e7d777", "#9cc3d5", "#eef1ee"
def top_horse(g, x, yc, k):
    """Horse seen from above, nose to the left at x, true length and width."""
    L, W = H["nose_to_tail_m"]*k, H["widest_m"]*k
    g.e(x+L*.64, yc, L*.36, W/2, TAN); g.e(x+L*.27, yc, L*.14, W*.24, TAN); g.e(x+L*.12, yc, L*.12, W*.17, TAN)
def unit(key, fn, notes):
    d = D[key]; k = 120; x0, y0 = 90, 110; fa, L, W, ra = d["front_aisle"]*k, d["length"]*k, d["width"]*k, d.get("rear_aisle",0)*k; sw = stall_width(d)*k
    g = Svg(1000, 860, d["name"]+": plan and side view"); g.t(20, 50, "Metres. Reference horse 500 kg, 1.60 m at the withers. Concept drawing: not certified, not for manufacture.", fill="#666")
    T = fa+L+ra; g.r(x0, y0, T, W, FLOOR, sw=5); g.r(x0+4, y0+4, fa-8, W-8, "#f7f2e4", sw=1)
    g.t(x0+fa/2, y0+W/2-8, "Groom's", "middle"); g.t(x0+fa/2, y0+W/2+9, "aisle", "middle")
    for i in range(2):
        y = y0+i*(sw+d["divider"]*k); g.r(x0+fa, y+6, .30*k, sw-12, HAY, sw=1); g.t(x0+fa+.15*k, y+sw/2, "hay", "middle", rot=-90)
        top_horse(g, x0+fa+.55*k, y+sw/2, k); g.r(x0+fa, y+(0 if i else sw), L, d["divider"]*k if not i else 0, PAD, sw=1)
    if ra: g.t(x0+T-ra/2, y0+W/2, "Rear aisle", "middle"); g.l(x0+fa+L, y0, x0+fa+L, y0+W, "#666", 3)
    else:
        rl = d["ramp_length"]*k; g.r(x0+T, y0+10, rl, W-20, "#ddd", dash="6 4"); g.t(x0+T+rl/2, y0+W/2, "Ramp", "middle"); g.t(x0+T+rl/2, y0+W/2+18, "full width", "middle")
    g.dim(x0+fa, y0-16, x0+fa+L, y0-16, f'stall {d["length"]:.2f}'); g.dim(x0, y0-16, x0+fa, y0-16, f'{d["front_aisle"]:.2f}'); g.dim(x0-16, y0, x0-16, y0+sw, f'{stall_width(d):.2f}'); g.dim(x0-44, y0, x0-44, y0+W, f'inside {d["width"]:.2f}')
    if ra: g.dim(x0+fa+L, y0-16, x0+T, y0-16, f'{d["rear_aisle"]:.2f}')
    # side view
    yb = 700; hgt = d["height"]*k; top = yb-hgt; g.r(x0, top, T, hgt, "#fbfcfb", sw=5); g.r(x0, yb, T, 10, "#999", sw=1)
    hx = x0+fa+.55*k; wy = yb-H["withers_m"]*k; L2 = H["nose_to_tail_m"]*k; g.l(x0+fa, yb, x0+fa, yb-1.0*k, "#446", 5); g.t(x0+fa-8, yb-1.0*k-8, "breast bar 1.00", "middle", size=11)
    g.e(hx+L2*.64, wy+.33*k, L2*.36, .33*k, TAN); g.o.append(f'<path d="M{hx+L2*.36:.0f} {wy+.12*k:.0f} L{hx+.30*k:.0f} {yb-.72*k:.0f} L{hx-.02*k:.0f} {yb-.18*k:.0f} L{hx+.12*k:.0f} {yb-.10*k:.0f} L{hx+.47*k:.0f} {yb-.60*k:.0f} L{hx+L2*.40:.0f} {wy+.5*k:.0f}z" fill="{TAN}" stroke="#6b4a2b" stroke-width="1.5"/>')
    for f in (.40,.47,.86,.93): g.l(hx+L2*f, wy+.6*k, hx+L2*f, yb, "#6b4a2b", 7)
    g.l(x0+fa, wy, x0+T, wy, "#b33", 1, "5 4"); g.dim(x0+T-ra-14, top, x0+T-ra-14, wy, "0.80 clear"); g.t(x0+fa+8, wy-6, "withers", fill="#b33", size=11)
    g.dim(x0-16, top, x0-16, yb, f'inside {d["height"]:.2f}'); g.t(hx-.1*k, yb-.02*k, "head reaches the floor", size=11)
    for i in range(3): g.r(x0+fa+(.35+i*.95)*k, top+8, .55*k, .28*k, PAD, sw=1); g.t(x0+fa+(.62+i*.95)*k, top+26, "vent", "middle", size=11)
    if not ra: g.l(x0+T, yb, x0+T+(d["ramp_length"]**2-d["floor_height"]**2)**.5*k, yb+d["floor_height"]*k, "#666", 5); g.t(x0+T+30, yb-10, "ramp 15°")
    for i, n in enumerate(notes): g.t(20, 785+i*20, n)
    g.save(fn)
unit("L2", "land-trailer.svg", ["Rear ramp plus front escape door. Center partition and breast bars open from outside, with horses leaning on them.", "Two exhaust fans per side on their own battery. Sensors at each horse's nose. Camera on each horse.", "Partition is solid above, open below knee height so each horse can spread its legs."])
unit("A2", "air-stall.svg", ["Footprint 5.50 m long: fits a 20 ft main-deck pallet (6.06 x 2.44 m) with room for restraint fittings.", "The groom can reach both heads and both tails in flight. Liquid-tight floor pan. No exposed metal in the kick zone.", "Needs structural testing, aviation approval and the airline's acceptance before any flight."])
# sea stable
k = 62; g = Svg(1000, 760, "BEW-S6 sea stable: six loose boxes around a walking aisle"); g.t(20, 50, "Metres. Concept drawing: not class-approved, not for construction.", fill="#666")
x0, y0 = 95, 100; b, loop = 3.66, 3.0; W = 3*b*k; T = (2*b+loop)*k; aisle = 1.5*k
g.r(x0-loop*k*0, y0, W+2*loop*k*0, T, FLOOR, sw=5)
for r in (0,1):
    y = y0 if r == 0 else y0+(b+loop)*k
    for c in range(3):
        g.r(x0+c*b*k, y, b*k, b*k, "#f6efdc", sw=3); top_horse(g, x0+c*b*k+.55*k, y+b*k/2, k); g.t(x0+c*b*k+8, y+18, f"Box {r*3+c+1}", bold=1); g.r(x0+c*b*k+b*k-.75*k, y+(b*k-.45*k if r==0 else 6), .6*k, .35*k, HAY, sw=1)
        g.l(x0+(c+.33)*b*k, y+(b*k if r==0 else 0), x0+(c+.67)*b*k, y+(b*k if r==0 else 0), "#2a7", 7)
g.t(x0+W/2, y0+(b+loop/2)*k+5, "Walking aisle, rubber floor: every horse out at least twice a day, sea permitting", "middle", bold=1)
sx = x0+W+16
for i, (n, c) in enumerate((("Vet bay, scales, sling hoist", "#dbe9ef"), ("Feed, hay, fire-safe store", "#f3ecc3"), ("Grooms: window to boxes", "#e6e0ee"), ("Fans, water, power (all x2)", "#e2e2e2"))): g.r(sx, y0+i*T/4, 194, T/4-4, c, sw=2); g.t(sx+97, y0+(i+.5)*T/4, n, "middle", size=12)
g.dim(x0, y0-14, x0+b*k, y0-14, "3.66"); g.dim(x0-16, y0, x0-16, y0+b*k, "3.66"); g.dim(x0-16, y0+b*k, x0-16, y0+(b+loop)*k, "3.00")
for i, n in enumerate(("Place low and amidships, where a ship moves least. Horses are loose in the boxes and choose their own way to stand.", "Grilles between boxes let neighbors touch noses. Green lines are doors onto the aisle; each box also has a second exit.")): g.t(20, y0+T+34+i*20, n)
g.save("sea-stable.svg")
# checkpoint
k = 22; g = Svg(1000, 580, "BEW-C2 checkpoint camp, two horses"); g.t(20, 50, "Metres. Paddock 20 x 20 m: 80 m of fence, 200 square metres per horse. Move it daily.", fill="#666")
x0, y0 = 80, 100; q = 20*k; g.r(x0, y0, q, q, "#e6f0dc", "#d80", 3, "10 4"); g.dim(x0, y0-12, x0+q, y0-12, "20.0"); g.dim(x0-14, y0, x0-14, y0+q, "20.0")
g.r(x0+30, y0+30, 6*k, 3*k, "#d9d4c8"); g.t(x0+30+3*k, y0+30+1.6*k, "Shelter 6 x 3", "middle")
for a, c in ((200,250),(265,315)): top_horse(g, x0+a, y0+c, k*1.0)
for a, c in ((60,390),(330,60),(360,360)): g.e(x0+a, y0+c, 14, 14, HAY); g.t(x0+a, y0+c+30, "hay", "middle", size=11)
g.r(x0+q-70, y0+190, 40, 26, "#8fc6e0"); g.t(x0+q-50, y0+232, "water", "middle", size=11); g.r(x0+q-3.4*k, y0+q-6, 3*k, 12, "#2a7", sw=0); g.t(x0+q-60, y0+q+26, "gate: two handles, opens inward", "middle", size=11)
sx = x0+q+50
for i, n in enumerate(("1  Ask the land manager first. Check water, footing, shade, toxic plants.", "2  Fence test: over 3,000 V all round before turning horses out.", "3  More hay piles than horses, 5 m or more apart, so nobody is pushed off.", "4  Riders sleep upwind, within hearing.", "5  Bear country: feed, tack and food in bear-resistant containers,", "    about 100 m from horses and tents, or as local rules say.", "6  Highline only as a backup, never all night by default.", "7  Vet, hospital, road access and coordinates on the card.", "8  Scatter or pack out manure and hay. Leave no trace.")): g.t(sx, y0+20+i*30, n, size=12.5)
g.save("checkpoint.svg")
