# Sauvage at Home: One DIY Recipe

[![make.fun · u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/WaterRainCat/sauvage-at-home-diy-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/WaterRainCat/sauvage-at-home-diy-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

An original inspired-by DIY perfume recipe that rebuilds the Dior Sauvage
scent at home from its public notes: Calabrian bergamot on top, Sichuan
pepper, lavender and star anise in the heart, ambroxan and vanilla at the
base. Every material carries a measurable proportion (drops and millilitres),
a mixing order, a maceration time, a dilution step to a stated final
concentration, and the safety notes a home blender needs.

## Run

```sh
python3 main.py            # writes entry.txt to /output
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or to a directory of your choice
```

Python 3.13, standard library only. Output is deterministic: two runs
produce byte-identical `entry.txt` (885 characters, UTF-8).

## The recipe (30 mL eau de toilette, 12%)

Concentrate (3.6 mL), mixed base to top in a 30 mL amber glass bottle:
ambroxan 10% — 10 drops (0.5 mL); vanilla absolute 10% — 12 drops
(0.6 mL); lavender oil — 16 drops (0.8 mL); Sichuan pepper oil — 6 drops
(0.3 mL); star anise oil — 4 drops (0.2 mL); Calabrian bergamot oil
(bergaptene-free) — 24 drops (1.2 mL), added last. Macerate 14 days in a
cool dark place, shaking daily (usable after 48 h), then dilute with
26.4 mL perfumer's alcohol (95% ethanol) to 30 mL, chill 24 h, filter and
rest 1 week. Safety: patch-test one diluted drop on the inner forearm for
24 h; alcohol is flammable — no flames, ventilate; bergamot is phototoxic —
avoid sun on sprayed skin; store upright, cool and dark, use within
12 months.

See [IDEA.md](IDEA.md) for the design notes and [LICENSE](LICENSE) (MIT).
