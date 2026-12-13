# Run 5 extras (read only, after the 2 hour run; raw: diag.json, dist.json, probe.txt, dist.txt)

## Packer 9 Q input belts (electronic components), /s and items per tile (4 = full)
| net | copy | lane L | lane R |
|---|---|---|---|
| 149 | plain | 0.56 (4.0) | 28.19 (4.0) |
| 150 | mirrored | 28.13 (4.0) | 0.68 (4.0) |
| 151 | plain | 0.84 (4.0) | 27.82 (4.0) |
| 152 | mirrored | 20.68 (4.0) | 0.35 (4.0) |

The mirroring works: two copies take lane L, two take lane R.

## Electronic component makers
Full output 4.7% of samples (run 4: 8.2%).

## Lane L crossing inside the electronic components distributor
| | run 4 | run 5 |
|---|---|---|
| lane L in, left half / out, left half | 171.6 / 207.2 | 171.4 / 200.6 |
| lane L crossing right to left | 35.6 | 29.2 |
| highest lane L splitter line | 37.5 | 37.0 (limit 37.5) |
| lane R crossing right to left | about -4 | 26.6 |

Some splitter lines are still close to the lane limit, but every recipe is now met.
