# BriansEquineWelfare
Standards and Technologies for the humane treatment of horses so that they may fully enjoy the benefits of serving us as our ride companions on trips like to Alaska to go salmon river fishing.


Same price levels as [SophiesBakeries](https://github.com/bcroner/SophiesBakeries): $10.0K, $1.00M, $100M, $10.0B and $1.00T upfront, plus one third of that each month. The $10.0K level is priced per pair of horses. Every level meets the same welfare standard.

## Specification

Version 0.1, draft:

- [docs/SPEC.md](docs/SPEC.md): all five price levels
- [docs/WELFARE.md](docs/WELFARE.md): the standard, and how to score a horse's happiness
- [docs/DESIGNS.md](docs/DESIGNS.md): land trailer, air stall, sea stable, checkpoint camp
- [docs/TRAVEL.md](docs/TRAVEL.md): travel plans, including the Alaska salmon ride
- [docs/TIER-10K.md](docs/TIER-10K.md): the $10.0K level in detail
- [docs/CHECKPOINT-CARD.md](docs/CHECKPOINT-CARD.md): one page to print for each stop

Set your own horses and home in `data/config.json`, then run `python3 tools/make_trips.py`. Buying the horses is not part of any price level.

Check every design, trip and budget with `python3 tools/welfare.py`. The equipment is at concept stage: not certified, and not ready to build.
