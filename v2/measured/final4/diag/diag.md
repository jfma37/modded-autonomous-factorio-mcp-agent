# Why the fourth run gives 0.963 /s: electronic components, lane imbalance

Read only (`probe.py`, raw data `diag.json`): 120 game seconds after the run, no entity changed. Lane 1 = L, lane 2 = R
(transport line index). Nets 133 and 138 had no straight tile, their rates are not measured.

## Chain back from the robot brain (short.py)
robot brain (19.7% of samples short) <- advanced processing unit (10.6%, of processing unit) <- processing unit (8.0%, of
advanced circuit) <- advanced circuit (9.4%, of cp advanced circuit board) <- cp advanced circuit board (8.3%, of
electronic components).

## At the electronic components distributor
| place | lane L | lane R | reading |
|---|---|---|---|
| 12 distributor outputs, total | 271 /s | 326 /s | 597 /s delivered, 620 /s needed at 1.0 (3.8% short) |
| 4 outputs into pack9 Q (each) | 0.3 to 0.9 /s, full and standing | about 28 /s (one column 17.6) | pack9 takes only lane R |
| distributor inputs from the makers | several blocked (10.5 to 25.6 /s, 4 items per tile) | at what the makers put out | L has surplus, R has none |
| cp advanced board columns (need 64 /s each) | 32.5 to 34.6 /s | 28.0 to 28.2 /s | get 60.8 to 62.5 /s |
| electronic component makers | | | 91.6% working, 8.2% full output |

**Cause:** pack9 draws its whole share (about 108 /s) from lane R only. Splitters do not move items between lanes, so
lane R runs out while lane L backs up to the makers. The missing 3.8% matches the measured 0.963 /s.

## Fix options (not applied, not tested, need the owner's go-ahead)
1. Feed two of the four pack9 copies from lane L instead of lane R (swap lanes before them, or re-aim their Q pickup).
2. Make the pack9 Q inserters take from both lanes.

Not checked: whether another distributor has the same imbalance once this one is fixed.
