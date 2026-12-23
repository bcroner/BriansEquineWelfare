# Travel plans, version 0.1

Write each trip as a file like [`data/trip-alaska-road.json`](../data/trip-alaska-road.json), then run `python3 tools/welfare.py trip data/YOUR-TRIP.json`. It checks hours, water, rest days, loads, seasonal closures and paper expiry. **A plan that fails does not leave.**

## 1. Which way to go

| Way | Use it when | Main risk |
|---|---|---|
| **Ride a local horse** | Your horse gains nothing from the journey | None to your horse |
| **Road** | Every day can stay under 8 hours, with paddocks at night | Many days of travel |
| **Air** | An ocean is in the way | Long confinement, breathing illness |
| **Sea** | Not yet. Only after BEW-S6 passes its trials | Days without steady footing |

## 2. Every checkpoint needs

A named person who has said yes, a paddock, clean water, hay, a vet within 60 minutes or a written plan if not, road access for a trailer, and a second checkpoint in case the first fails. **[proposed]** Fill in one [checkpoint card](CHECKPOINT-CARD.md) for each.

**Someone checks the next checkpoint in person or by phone the day before you arrive.** If hay, water or fencing is not ready, you stay where you are.

## 3. Alaska salmon ride, summer 2027

Two horses, two riders, a driver, from the Washington border. The sample plan **passes every rule**.

**From your own home:** set `miles_to_border` in [`data/config.json`](../data/config.json) and run `python3 tools/make_trips.py`. It adds road days of about 270 miles, puts in the rest days, and moves the departure earlier so the first ride stays on July 8. It always crosses at Sumas, WA. From the Midwest or East another crossing is probably shorter, so replace the first legs in `tools/make_trips.py`.

| Dates | What | |
|---|---|---|
| Jun 18 to Jul 4 | Sumas, WA to Hope, AK through Canada | 13 road days, 4 rest days, about 2,350 mi. Longest day 7.2 h |
| Jul 5 to 7 | Recover at Hope, temperatures twice daily | 72 h before riding |
| Jul 8 and 9 | Ride out and back on the Resurrection Pass Trail | 10 and 12 mi |
| Jul 10 | Haul to Cooper Landing | about 50 mi |
| Jul 11 | Ride from the south end | 10 mi |
| Jul 12 and 13 | **Fish the Russian River** while the horses graze | |
| Jul 14 to 30 | Home | 13 road days, 4 rest days |

**Why these dates.** The trail is [closed to saddle and pack stock April 1 to June 30](https://www.fs.usda.gov/r10/chugach/recreation/trails/resurrection-pass-trail-south). Sockeye on the Russian River [may be kept June 11 to August 20](https://www.recreation.gov/camping/poi/232213). Both are true only **July 1 to August 20**. Fishing rules change by emergency order, so check Alaska Fish and Game that week.

**Why day rides, not the whole 39-mile trail.** Two horses can carry their riders but not four days of feed too. Two riders going through would need **two pack horses** with 5 kg of feed a day each and grazing for the rest, or three if there is no grazing. That suits the $1.00M tier.

**Why not the ferry.** The state ferry takes horses [in a vehicle by prior arrangement](https://regulations.justia.com/states/alaska/title-17/chapter-70/article-1/section-17-aac-70-120), but owners reach the car deck [only about every 8 hours, for 15 minutes](https://petfriendlytravel.com/?p=6611). This standard needs 30 minutes every 4 hours, and nights loose. It fails.

**The honest question.** This is about 119 hours in a trailer for three rides. Flying to Anchorage would cut the travel to a day or so each way; get a quote and compare. Hiring Alaskan horses cuts it to zero. The road plan makes most sense for a longer stay.

**Still to confirm:** road mileages (approximate), every overnight paddock, whether horses may graze or stay near the Russian River, and bear-safe storage rules.

### Papers

| Paper | Timing |
|---|---|
| Coggins (EIA) test, negative | Within [180 days for Alaska](https://dec.alaska.gov/eh/vet/import/horses) and [6 months for Canada](https://aphis.prod.usda.gov/sites/default/files/ca_eq_6_16_5.pdf) |
| International health certificate, endorsed by USDA | [Valid 30 days from the exam](https://www.aphis.usda.gov/media/document/22555/file) |
| Alaska import permit | From the State Veterinarian through your vet; [valid 30 days](https://dec.alaska.gov/eh/vet/import/horses) |
| **New exam and certificate in Alaska for the trip home** | The first set expires on July 14 in this plan |

Two warnings:

- **Screwworm:** Canada [refuses animals](https://www.aphis.usda.gov/ht/live-animal-export/export-live-animals-canada) that were in or passed through an affected state in the 21 days before. Check the current list.
- **Agencies disagree in print:** Alaska's page says the endorsed international certificate is enough, while an [older USDA sheet](https://usbiotechnologyregulation.mrp.usda.gov/sites/default/files/TraveltoandfromAlaska_0.pdf) wants a separate interstate one. Have your vet ask both offices, by email.

## 4. Crossing an ocean by air

The template [`data/trip-ocean-air.json`](../data/trip-ocean-air.json) passes with 16 hours from loading to unloading.

| When | What |
|---|---|
| 6 months | Ask the destination country's vet authority for its import rules, tests and quarantine. **If quarantine means isolation from other horses, choose another destination** |
| 3 months | Book two stall spaces per horse if BEW-A2 is not available, never three horses to a stall. Practice standing in a mock stall |
| 2 weeks | Vet exam. Confirm that your groom flies with the horses |
| Day −1 | Full rest and vet check beside the airport |
| Flight | Hay at floor level and heads free from the start. Water every 4 hours and at every stop. Hold 10 to 18°C. No waiting on the tarmac above 25°C without cooling |
| Landing | Walk, graze, drink. Temperatures twice daily for 72 hours |
| Day +4 at the earliest | First easy ride, if the vet agrees |

Budget [$10,000 to $30,000 per horse, one way](https://horseracingsense.com/how-much-does-it-cost-to-fly-a-horse-overseas/), and expect the top of that range or beyond for extra space.

## 5. When things go wrong

| If | Then |
|---|---|
| A horse refuses to load | Stop for the day. Never force it. Find out why |
| Over 25°C inside | Find shade, open everything, wet the horse and keep air moving, unload if safe |
| Breakdown | Fans on battery. Unload only behind a barrier away from traffic. Call the backup hauler named in the plan |
| Colic, injury, fever | Call the vet on the card. The trip waits |
| Border or airport delay over 2 hours | Hay, water, and ask for a place to unload |
| Smoke, storm, flood | Stay put or turn back. No destination is worth it |
