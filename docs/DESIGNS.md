# Equipment designs, version 0.1

Four designs cover land, air, sea and camp. They are **concept designs**: dimensions and first calculations, checked against [WELFARE.md](WELFARE.md). None is certified or ready to manufacture. Sizes are in [`data/designs.json`](../data/designs.json); `python3 tools/draw.py` redraws them.

## 1. Why new equipment

What people buy today mostly fails this standard for a 500 kg, 1.60 m horse:

| Equipment | Width per horse | Length | Height | Verdict |
|---|---|---|---|---|
| **Needed** | **1.05 m** | **3.30 m** | **2.35 m** | |
| [Typical 2026 two-horse trailer](https://www.nationaltrailersource.com/inventory/2026-bar-m-2-horse-straight-load-bumper-pull-trailer-39630/), 6 ft 9 in × 7 ft 6 in | 1.00 m | measure | 2.29 m | **Just fails** |
| [Air stall, three horses](https://migflug.com/afterburner/wp-content/uploads/sites/4/2026/11/iata-live-animals-regulations-container-requirements-pets-racehorses-infographic.html) (economy) | 0.77 m | 3.17 m | 2.43 m | **Fails badly** |
| Air stall, two horses (business) | 1.14 m | 3.17 m | 2.43 m | **13 cm short with hay in the stall.** Best available today |
| **BEW-L2 and BEW-A2** | **1.11 m** | **3.40 m** | **2.40 m** | **Pass** |

A smaller horse, up to about 1.53 m (15.1 hands) and 0.60 m wide, does fit the common trailer if the length is right.

Width matters: over 12 hours, horses in [wide bays lost their balance a third as often](https://pmc.ncbi.nlm.nih.gov/articles/PMC7022509) as horses in single bays. The study was small and not randomized.

## 2. BEW-L2: land trailer for two

![Land trailer](img/land-trailer.svg)

| Part | Requirement |
|---|---|
| Suspension and brakes | Air or rubber-torsion suspension, electric brakes on every wheel |
| Air | 1,022 m³/h for both horses, against a European minimum of 589. Each side's fans can carry the whole load |
| Fan battery | About 57 W, so 0.5 kWh runs 8 hours parked |
| Partition | Three 63.5 × 5 mm 6061-T6 aluminum rails, padded. One horse leaning with a 1.5 shock factor gives 128 MPa: 1.9 times below yield |
| Floor | One-piece, drained, non-slip rubber over aluminum. Hoof load for design: 10 kN on 80 cm² |
| Exits | Rear ramp and a front door big enough for a horse. Every latch works from outside with a horse leaning on it |
| Alarms in the cab | Over 25°C, CO₂ over 2,000 ppm **[proposed]**, fan failure, horse down (camera) |
| Water | 120 L: 40 L per horse per day, plus half again |

**Facing direction is left open.** The same study found rear-facing horses worked less at balancing yet lost balance more often, possibly because of the truck. The breast bars and hay fit either end, so prototypes can test both.

## 3. BEW-A2: air stall for two

![Air stall](img/air-stall.svg)

- Uses a 20 ft pallet, twice the length of today's standard stall. That is the main cost: fewer horses per flight.
- One groom per stall, seated within reach **[proposed]**. Working practice today is about [one per 3 to 5 horses](https://migflug.com/afterburner/wp-content/uploads/sites/4/2026/11/iata-live-animals-regulations-container-requirements-pets-racehorses-infographic.html).
- At least 16% open wall area, split between the sides, and at least 21 cm above the head, from the [world air-transport guidance](https://www.woah.org/fileadmin/Home/eng/Health_standards/tahc/2024/en_chapitre_aw_air_transpt.htm).
- No firearm is allowed aboard, so the emergency plan is agreed with the vet and airline before loading.
- **It must be approved before it flies:** structural tests to aviation loads, a cargo-unit approval, the airline's loading manual, and the current IATA Live Animals Regulations, which were not available for this draft.

**A private jet cannot do this job.** The stall is 2.40 m high inside; even a Gulfstream G700-size cabin is roughly 1.9 m. Horses need a freighter. A jet from [BriansPrivateJets](https://github.com/bcroner/BriansPrivateJets) can carry people alongside, but at least one person the horse knows should fly with the horse.

## 4. BEW-S6: sea stable for six

![Sea stable](img/sea-stable.svg)

A horse should not stand in a narrow stall for a week, so the sea design is a stable, not a stall.

- Loose boxes 3.66 × 3.66 m (12 × 12 ft): room to turn, lie down and face any way.
- For six horses over 14 days, half again in reserve: 1,260 kg of hay and 5,040 L of water, plus desalination.
- Two separate fan and power systems, at 3,070 m³/h together. A vet aboard, and a sling for a horse that cannot stand.
- Horses cannot vomit, and rough sea stops both exercise and rest. **Do not sail, or divert, if waves over 2.5 m are forecast [proposed].**
- **Prove it first:** one sheltered 24-hour trial, then 72 hours, with published happiness scores, before any ocean.
- A 2 km yacht from [BriansBoats](https://github.com/bcroner/BriansBoats) would be a natural host: size reduces motion.

## 5. BEW-C2: checkpoint camp

![Checkpoint](img/checkpoint.svg)

Goes up in about 30 minutes and fits the trailer. Horses must learn electric fencing at home first. A permanent checkpoint adds a well, shelters, a round pen, hay store, vet room, bunkhouse and a quarantine paddock 50 m away.

## 6. Before anything is built

1. An equine vet and a transport engineer review the dimensions.
2. Build a plywood mock-up of BEW-L2, parked. Do ten horses walk in and rest willingly?
3. Then a welded prototype, tested with weights before horses.
4. Then drives of 30 minutes, 2 hours and 8 hours, with heart rate and video.
