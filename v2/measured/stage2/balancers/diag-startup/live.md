# Live probe of the stage 2 start (balancers, a55cdaa blueprint), minutes 0-25

Save: factorio-testworld-v2-before-run-s2-balancers-2, final_s2.txt (134,019 entities) imported + bootstrapped, 51 samples every 30 game s, crude top-up on. Nothing committed.

## Brains, power, fluids (every 2 min)

| min | brains | MW | HCl | H2O2 | heavy oil | HNO3 | FeCl3 | H2SO4 | pet. gas |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | None | None | None | None | None | None | None |
| 2 | 0 | 951 | 0.008 | 0.009 | 0.034 | 0.042 | 0.041 | 0.08 | 0.972 |
| 4 | 0 | 1184 | 0.234 | 0.009 | 0.151 | 0.089 | 0.137 | 0.279 | 0.973 |
| 6 | 2 | 954 | 0.348 | 0.009 | 0.073 | 0.135 | 0.22 | 0.467 | 0.99 |
| 8 | 15 | 1045 | 0.343 | 0.009 | 0.011 | 0.179 | 0.302 | 0.55 | 0.982 |
| 10 | 61 | 1137 | 0.343 | 0.009 | 0.03 | 0.217 | 0.36 | 0.634 | 0.985 |
| 12 | 118 | 969 | 0.329 | 0.009 | 0.131 | 0.257 | 0.407 | 0.718 | 0.985 |
| 14 | 163 | 675 | 0.331 | 0.009 | 0.157 | 0.298 | 0.491 | 0.797 | 0.991 |
| 16 | 163 | 552 | 0.328 | 0.009 | 0.22 | 0.342 | 0.609 | 0.849 | 0.994 |
| 18 | 176 | 448 | 0.325 | 0.009 | 0.221 | 0.386 | 0.756 | 0.89 | 0.994 |
| 20 | 193 | 376 | 0.141 | 0.009 | 0.219 | 0.431 | 0.902 | 0.925 | 0.997 |
| 22 | 200 | 281 | 0.107 | 0.009 | 0.219 | 0.476 | 1.0 | 0.953 | 0.997 |
| 24 | 200 | 252 | 0.331 | 0.009 | 0.219 | 0.522 | 1.0 | 0.976 | 0.999 |

## Distributor belts: mean items per tile (both lanes, 8 = full) at input end / output start, and empty outputs

| distributor | min 2 | min 5 | min 10 | min 15 | min 25 |
|---|---|---|---|---|---|
| dist2:bob-alumina | 1.5 / 2.5 / 0of2 empty | 3.0 / 5.5 / 0of2 empty | 3.5 / 5.5 / 0of2 empty | 6.0 / 7.5 / 0of2 empty | 7.5 / 8.0 / 0of2 empty |
| dist2:bob-aluminium-plate | 0.0 / 0.0 / 4of4 empty | 4.0 / 2.2 / 0of4 empty | 5.5 / 5.5 / 0of4 empty | 6.0 / 6.0 / 0of4 empty | 7.0 / 8.0 / 0of4 empty |
| dist2:bob-bauxite-ore | 7.0 / 8.0 / 0of2 empty | 7.0 / 8.0 / 0of2 empty | 7.0 / 8.0 / 0of2 empty | 7.0 / 8.0 / 0of2 empty | 7.0 / 8.0 / 0of2 empty |
| dist2:bob-calcium-chloride | 0.7 / 0.5 / 2of4 empty | 0.7 / 1.5 / 0of4 empty | 4.7 / 1.0 / 1of4 empty | 1.0 / 0.8 / 1of4 empty | 0.7 / 0.2 / 3of4 empty |
| dist2:bob-gold-ore | 6.5 / 6.7 / 0of3 empty | 7.0 / 6.7 / 0of3 empty | 6.5 / 6.7 / 0of3 empty | 7.0 / 8.0 / 0of3 empty | 7.0 / 8.0 / 0of3 empty |
| dist2:bob-gold-plate | 1.7 / 2.0 / 0of3 empty | 1.7 / 5.0 / 0of3 empty | 3.7 / 7.7 / 0of3 empty | 5.0 / 7.7 / 0of3 empty | 5.0 / 7.7 / 0of3 empty |
| dist2:bob-limestone | 7.5 / 8.0 / 0of3 empty | 7.5 / 8.0 / 0of3 empty | 5.5 / 6.7 / 0of3 empty | 7.5 / 8.0 / 0of3 empty | 7.5 / 8.0 / 0of3 empty |
| dist2:bob-quartz | 7.0 / 8.0 / 0of4 empty | 7.0 / 8.0 / 0of4 empty | 7.0 / 8.0 / 0of4 empty | 7.0 / 8.0 / 0of4 empty | 7.0 / 8.0 / 0of4 empty |
| dist2:bob-salt | 5.3 / 7.0 / 0of2 empty | 6.3 / 7.0 / 0of2 empty | 7.7 / 8.0 / 0of2 empty | 7.7 / 8.0 / 0of2 empty | 7.7 / 8.0 / 0of2 empty |
| dist2:bob-silicon-plate | 0.0 / 0.0 / 7of7 empty | 1.3 / 0.1 / 6of7 empty | 0.3 / 0.6 / 4of7 empty | 0.7 / 0.1 / 6of7 empty | 0.0 / 0.3 / 6of7 empty |
| dist2:bob-silver-plate | 3.0 / 1.0 / 1of5 empty | 3.0 / 0.8 / 2of5 empty | 3.0 / 6.0 / 0of5 empty | 7.0 / 8.0 / 0of5 empty | 7.0 / 8.0 / 0of5 empty |
| dist2:bob-sodium-hydroxide | 2.3 / 3.0 / 0of3 empty | 6.0 / 7.7 / 0of3 empty | 6.0 / 7.7 / 0of3 empty | 6.0 / 7.7 / 0of3 empty | 6.0 / 7.7 / 0of3 empty |
| dist2:bob-tin-ore | 7.5 / 8.0 / 0of10 empty | 7.7 / 8.0 / 0of10 empty | 7.7 / 8.0 / 0of10 empty | 7.7 / 8.0 / 0of10 empty | 7.7 / 8.0 / 0of10 empty |
| dist2:bob-tin-plate | 3.8 / 4.8 / 0of15 empty | 7.3 / 8.0 / 0of15 empty | 6.2 / 7.3 / 0of15 empty | 7.3 / 8.0 / 0of15 empty | 7.3 / 8.0 / 0of15 empty |
| dist2:bob-titanium-plate | 0.0 / 0.0 / 2of2 empty | 0.0 / 1.0 / 0of2 empty | 1.0 / 0.0 / 2of2 empty | 0.0 / 0.0 / 2of2 empty | 0.0 / 0.0 / 2of2 empty |
| dist2:carbon | 1.5 / 2.0 / 0of6 empty | 3.0 / 6.5 / 0of6 empty | 4.0 / 6.7 / 0of6 empty | 6.5 / 8.0 / 0of6 empty | 7.0 / 8.0 / 0of6 empty |
| dist2:coal | 7.5 / 6.1 / 0of15 empty | 7.4 / 6.3 / 0of15 empty | 7.4 / 8.0 / 0of15 empty | 7.6 / 8.0 / 0of15 empty | 7.6 / 8.0 / 0of15 empty |
| dist2:copper-ore | 7.5 / 8.0 / 0of15 empty | 7.5 / 8.0 / 0of15 empty | 7.5 / 8.0 / 0of15 empty | 7.5 / 8.0 / 0of15 empty | 7.5 / 8.0 / 0of15 empty |
| dist2:copper-plate | 2.3 / 4.7 / 1of23 empty | 3.9 / 6.2 / 1of23 empty | 3.7 / 6.3 / 1of23 empty | 4.3 / 7.4 / 0of23 empty | 4.4 / 7.8 / 0of23 empty |
| dist2:iron-ore | 5.7 / 8.0 / 0of4 empty | 7.0 / 8.0 / 0of4 empty | 7.0 / 8.0 / 0of4 empty | 7.0 / 8.0 / 0of4 empty | 7.0 / 8.0 / 0of4 empty |
| dist2:iron-plate | 1.7 / 3.4 / 0of7 empty | 6.8 / 7.9 / 0of7 empty | 7.7 / 7.7 / 0of7 empty | 7.7 / 7.9 / 0of7 empty | 7.7 / 7.9 / 0of7 empty |
| dist2:stone | 7.3 / 7.0 / 0of4 empty | 7.3 / 8.0 / 0of4 empty | 7.0 / 8.0 / 0of4 empty | 7.3 / 8.0 / 0of4 empty | 7.3 / 8.0 / 0of4 empty |
| dist2:sulfur | 1.2 / 1.8 / 1of4 empty | 2.4 / 3.5 / 0of4 empty | 1.0 / 2.0 / 0of4 empty | 0.4 / 1.8 / 1of4 empty | 0.8 / 0.8 / 2of4 empty |

## Splitter lane items (first 12 of carbon, limestone, iron-plate, silicon-plate, titanium-plate distributors)
See live.json key sp (8 lanes per splitter); no splitter shows one lane full and the other empty beyond normal start-up fill.

## Deadlock found at minute 25 (read live on the world)

- 36 of 42 hydrogen-chloride machines wait for fluid: chlorine 0-12 per machine (needs 12.5), hydrogen 40 (plenty).
- Chlorine pipe segments 707/33,200 and 128/31,800 are empty, overflow valve chlorine header 0.02; hydrogen segments 29,454/29,900 and 20,935/21,000 are full.
- 46 of 55 brine electrolysis machines are full_output with 100 sodium hydroxide each in the output slot (4,600 total), 0 chlorine and 0 hydrogen inside. Only 9 work (529 NaOH).
- Brine electrolysis makes 1 NaOH + 25 chlorine + 10 hydrogen per craft; the NaOH has no taker, so chlorine is never made.
- sodium-hydroxide distributor belts are full (in 6.0, out 7.7 items per tile from minute 5).
- Chain effect: no chlorine -> HCl starved -> calcium chloride starved (fluid shortage 28-35 of 37) -> silicon and titanium plate starved (item shortage 33-44 of 44) while carbon and limestone pile up output-blocked.

## Raw data
live.json (tracked end tiles, splitters, 51 samples), live_console.txt, live.py