# The welfare standard, version 0.1

**One rule sits above the rest: every price level meets the same welfare standard.** More money buys distance, comfort for people and more horses helped. It never buys a horse out of a rule, and a small budget never excuses breaking one.

Each rule is marked **E** (published evidence or official guidance) or **P** (proposed here; needs an equine vet's and the owner's yes). The numbers live in [`data/standard.json`](../data/standard.json), and `python3 tools/welfare.py` checks designs and trips against them.

## 1. Before any trip

1. **Ask whether this trip is good for this horse.** If the honest answer is no, ride a local horse at the destination and leave yours home with its friends. That is a success under this standard.
2. **Never alone.** At least two compatible horses travel and camp together. **P**
3. **Fit to travel.** A vet examines each horse and may cancel the trip. Nobody overrules the vet. **P**
4. **Willing to load.** The horse walks on calmly, on a loose lead, on three separate days before departure. No whips, prods, ropes behind the legs or forced loading. **P**
5. **No routine sedation.** [World animal-health guidance](https://www.woah.org/fileadmin/Home/eng/Health_standards/tahc/2024/en_chapitre_aw_air_transpt.htm) reserves it for a specific problem, given by a vet or trained person. **E**
6. **The way home is paid for first,** along with emergency vet care. No horse is sold or left behind because money ran out. **P**

## 2. Space and air

| Rule | Value | Reference horse* | Basis |
|---|---|---|---|
| Stall width | Widest point + 0.40 m | 1.05 m | **E** [EFSA](https://efsa.europa.eu/sites/default/files/2022-09/PLS-equine-transport.pdf) |
| Stall length | Nose to tail + 0.40 m, and + 0.50 m more if hay hangs in the stall | 3.30 m | **E** [EFSA full opinion](https://zaguan.unizar.es/record/150072/files/texto_completo.pdf) |
| Height | Withers + 0.75 m | 2.35 m | **E**, but weak: EFSA found no study that settles it |
| Head | Free to drop below the withers at all times. No cross-ties. Any tie at least 0.60 m | | **E** EFSA |
| Temperature inside | 25°C (77°F) at most | | **E** EFSA |
| Fresh air, hot weather | [142 L/s per horse](https://www.ontario.ca/page/horse-barn-ventilation), running when parked too | 511 m³/h | **E** for barns, applied here to vehicles |
| Ramp | 20° at most, non-slip, solid sides | | **P** (world guidance allows 25°) |

*500 kg, 1.60 m at the withers, 0.65 m at the widest, 2.40 m nose to tail. **Measure your own horse:** `python3 tools/welfare.py horse 500 1.60 0.65 2.40`.

That is 3.47 m² per horse, about twice the [1.75 m²](https://legislation.gov.uk/eur/2005/1/annex/I/chapter/VII/adopted/data.htm) European law requires on the road.

**Heat rule of thumb.** At this airflow, two horses warm the air by about 3°C. So above **22°C (72°F) outside**, travel at night, wait, or use air conditioning.

## 3. Time

| Rule | Value | Basis |
|---|---|---|
| Hay and water | Always available, or at least every 4 hours with 30 minutes parked | **E** EFSA |
| Road day | 8 hours at most, stops included | **P** |
| Rest day | A full day loose after every 3 road days | **P** |
| Overnight | Unloaded, loose, with a companion and hay | **P** |
| Flight day | 18 hours at most from loading to unloading, with a groom | **P** |
| Before riding after long travel | 72 hours | **P** |

Why 8 hours: EFSA reports signs of dehydration after 1 to 3 hours, hunger after 12, and breathing illness after 10 to 14. Stopping at 8 stays below the last two. **A flight across an ocean does not,** which is why it carries extra rules in [TRAVEL.md](TRAVEL.md).

## 4. Riding

- **Weight:** rider, tack and gear together at most [20% of the horse's weight](https://extension.umn.edu/agriculture/animals-and-livestock/horse/guidelines-for-weight-carrying-capacity-of-horses). **E** Pack horses 15%, the careful end of the [usual 15 to 20%](https://horseandrider.com/?p=4819), because a load does not balance itself. **E**
- **Distance:** 15 miles a day at most, 3 riding days in a row, then a day off. **P** Fit horses [can do more](https://equisearch.com/?p=9225); this is a holiday for them too.
- **Pulse:** 64 beats a minute or lower before going on after a stop, the [endurance-riding threshold](https://aerc.org/wp-content/uploads/2018/09/AERC_Rider_Handbook.pdf). If it stays higher after 20 minutes, the ride is over for the day. **P** for the 20 minutes.
- **Any lameness:** dismount. The horse is not ridden again until a vet clears it. **P**

## 5. Happiness, measured

Freedom from harm is the floor, not the goal. Score each horse every evening, 0 (no), 1 (partly) or 2 (yes). **P**

| | Question |
|---|---|
| Friends | Did it touch, groom or stand beside a companion? |
| Forage | Did it have hay or grass whenever it wanted? |
| Freedom | Was it loose for at least 12 hours? |
| Rest | Did it lie down or doze with a relaxed face? |
| Appetite | Did it eat, drink and pass manure as usual? |
| Body | No heat, swelling, rubs, or soreness under the saddle? |
| Mood | Soft eyes, ears moving, no pacing or pinned ears? |
| Choice | Did it come to you, and accept tack without protest? |
| Play | Did it explore, roll or play? |
| Tomorrow | Would you want its day? |

**16 to 20:** carry on. **11 to 15:** rest day, and fix what scored low. **10 or less, or a zero for Appetite or Body:** stop and call the vet. The scale is new and untested; section 7 says how to test it.

## 6. After travel

Take each horse's temperature twice a day for 72 hours. **Call a vet the same day for 38.5°C (101.3°F) or more, a cough, dullness, or not eating.** Travel pneumonia can kill quickly. **P** for the threshold: have your vet set it.

If a horse cannot be saved, a vet ends its suffering without delay. Every plan names that vet in advance.

## 7. What must be reviewed

- [ ] An equine vet has reviewed every **P** value.
- [ ] A transport specialist has reviewed sections 2 and 3.
- [ ] Two people score the same 20 horses with the happiness table and agree within 2 points.
- [ ] Trip records are published, including the bad ones.

This is a draft, not veterinary advice.
