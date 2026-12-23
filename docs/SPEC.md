# BriansEquineWelfare specification, version 0.1

**Status: draft.** Standards, equipment and travel plans so that horses enjoy the trips they take with us. The price levels and the one-third monthly rule are the same as in [SophiesBakeries](https://github.com/bcroner/SophiesBakeries).

Text marked **[proposed]** needs the owner's yes or no.

| Document | What it holds |
|---|---|
| [WELFARE.md](WELFARE.md) | The standard every level must meet |
| [DESIGNS.md](DESIGNS.md) | Land trailer, air stall, sea stable, checkpoint camp |
| [TRAVEL.md](TRAVEL.md) | Planning by road, air and sea; the Alaska salmon ride |
| [TIER-10K.md](TIER-10K.md) | The $10.0K level in detail |
| [CHECKPOINT-CARD.md](CHECKPOINT-CARD.md) | One page to print for each stop |

## 0. Your horses and your home

Both are settings, not fixed parts of the standard. Edit [`data/config.json`](../data/config.json): one entry per horse with its size and its rider's weight, and the road distance from home to the Washington border. Then run:

```
python3 tools/make_trips.py && python3 tools/welfare.py
```

Stall checks, rider loads, trip dates, papers and costs all follow. The values shipped are two 500 kg example horses starting at the border, and the figures in these documents use them.

## 1. Rules common to every level

| Rule | Meaning |
|---|---|
| Same welfare everywhere **[proposed]** | Money buys range and numbers, never an exception for a horse. |
| Upfront ceiling | The level's price, including sales tax. **Buying the horses is not included.** |
| Monthly ceiling | One third of it: keep, vet care, travel, staff, equipment and repairs. |
| Counting unit **[proposed]** | A pair of horses. No horse is planned for alone. |
| Family | SophiesBakeries models a family of 8. Eight riders fit from the $1.00M level up. |
| Lifetime care **[proposed]** | Every level pays into retirement for its horses. None goes to slaughter. |
| Riding is optional | A horse that stops enjoying it retires with its friends. |

## 2. The five levels

| Level | Monthly | Who it serves **[proposed]** | Reach |
|---|---|---|---|
| **$10.0K** | $3,333 | Your horses; the money covers equipment for 2 horses, 2 riders | Trailheads and checkpoints by rented trailer; Alaska by saving |
| **$1.00M** | $333,333 | A family of 8, 10 to 12 horses | Any road trip in its own rig, through rides with pack horses, chartered air |
| **$100M** | $33.3M | A region: thousands of visiting horses a year | 40 checkpoints, trucks, certified air stalls |
| **$10.0B** | $3.33B | Four continents | Own freighters, horse hotels at airports, ships if trials pass |
| **$1.00T** | $333B | Any horse, including those nobody rides | Continuous trails, vet schools, lifetime care |

How each price is divided (planning allocations, not quotes, from [`data/tiers.json`](../data/tiers.json)):

| $1.00M | |
|---|---|
| Track paddock, shelters, quarantine paddock, on leased land | $300K |
| Two BEW-L2 trailers or a six-horse truck, with tow vehicles | $330K |
| Two BEW-A2 prototypes and approval work | $150K |
| Kits, fitting and training for 10 horses | $90K |
| Emergency and lifetime-care fund | $130K |

| $100M | |
|---|---|
| 40 checkpoints | $44M |
| 30 climate-controlled trucks | $15M |
| 40 certified air stalls | $6M |
| Two horse hospitals, with partners | $16M |
| Training, research, published data | $7M |
| Lifetime-care fund | $12M |

| $10.0B | |
|---|---|
| Freighters, crews, ground stables | $3.6B |
| Two horse ships, **only if BEW-S6 passes** | $1.4B |
| 1,500 checkpoints | $2.4B |
| Airport and seaport horse hotels, quarantine, hospitals | $1.5B |
| Lifetime-care fund | $1.1B |

| $1.00T | |
|---|---|
| Continuous horse trails and land corridors | $420B |
| Checkpoints, water and grazing along them | $180B |
| Vet schools, hospitals, welfare research | $150B |
| Rescue and lifetime care for any horse | $200B |
| Landmark trailhead and school in Alaska | $50B |

As with the bakeries, the upper three prices only make sense as **programs with many sites**, not one place. The monthly third is a ceiling, not a target.

## 3. Decisions for the owner

Settled: herd size and home are configurable, and the $10.0K does not include buying horses.

1. **Herds larger than two:** three horses need about $13,000 of equipment. Should $10.0K be the price per pair, or should larger herds start at the $1.00M level?
2. **Is Alaska one long summer, or a short trip?** Under about two weeks there, flying the horses or riding local ones is kinder.
3. **Will you accept "no" from the vet and the horse** as final, at every level? The whole standard rests on it.

## 4. Road to version 0.2

1. An equine vet reviews every **P** value in WELFARE.md.
2. Measure the real horses, put them in `data/config.json` and rerun the checker.
3. Take one supported weekend trip and publish the scores.
4. Build the plywood mock-up of BEW-L2.
5. Quote air freight from Seattle to Anchorage, and Alaskan horses, against the road plan.
