# Why makers sit on full output while boards starve (v2 final build, 2026-12-13)

Read only on the running server: no entity, recipe or setting changed. 7,204 ticks (120 game s), game left unpaused.
Scripts: `probe.py`, `analyze.py`; raw data `diag2.json`, tables `tables.txt`. `diag2_run1_curved_tiles.json` is a first run
that undercounted on curved tiles: do not use its rates. Nets 33, 34, 36 and 189 had no straight tile: 30 s top-up (`diag2_topup.json`).

## Answer

Lane packer 7 (and its P side) moves too little integrated electronics into the cp advanced processing board.

| Place | Lane L | Lane R | Reading |
|---|---|---|---|
| Packed belt after pack7, integrated (need 18.8/s) | 16.8 to 17.2/s, 41% full | processing 8.4 to 8.7/s, 89 to 97% full (need 9.4) | integrated **missing** (sparse), processing **blocked** |
| Distributor output into pack7 P (8 belts incl. pack10) | 10.1 to 10.5/s, 23% | 6.3 to 7.2/s, 91 to 97% | L sparse, R **blocked**: the packer does not take it |
| pack7 P inserters (2 fast inserters each) | working 77 to 80% | waiting for space 20 to 23% | never waiting for items: **at their limit, about 8.5/s each** |
| Integrated makers' 8 belts (need 336/s, got 307) | 168/s, 49 to 61% | 139/s, five of them 96 to 97% | R **blocked** back from the distributor: these makers show full output |
| Distributor outputs, all 16 | 165/s | about 142/s | sum equals the input (307/s): the distributor loses nothing |

- cp advanced processing board: 90% working, 10% ingredient shortage (mean 1.6 of 23 machines short of integrated, 0.9 of processing).
  While short, the pickup tile holds 0.9 integrated items (full = 4) and 3.9 processing items: integrated is missing, processing is not.
  90% matches the measured 0.92 robot brains/s.
- Surplus integrated electronics has nowhere to go but the R lane, which backs up to the makers (integrated makers 9% full output).

## Other places

- cp processing board: no longer short in any real amount (mean under 0.1 machines of 40 per item); 8% full output.
  pack4 delivers exactly 24 + 16/s on 6 of 8. Columns 42 and 55 take less (27.7 and 24.7 of 40/s) with a full packed belt:
  **blocked by the consumer**, not starved.
- pack4 basic components input: L lane full and standing still, R lane carries all 16/s. Not a shortage.
- Processing electronics: makers' L lanes full (89 to 97%, blocked), R lanes sparse (9 to 29%, carrying all that is made).
  Distributor in 65.9/s, out 65.8/s of 72: it follows the 90% board rate. 11% of its makers on full output. Not the cause.
- Tinned copper cable and silicon wafer into the integrated makers (in8/26/44/62 and in9/27/45/63): all lanes 84 to 99% full.
  **Blocked (plenty)**, not missing. The same for plastic (one lane per belt carries it, both lanes full).
  Integrated makers have 0% ingredient shortage.

## Fix options (not applied, need the owner's go-ahead)

1. A third fast inserter, or one express inserter, on the P side of pack7 (7 copies; pack4 uses 3 fast inserters for 24/s).
2. Check the pack7 Q side afterwards: one fast inserter for 9.4/s, close to the about 8.5/s seen per inserter.
   Its packed lane is full today, so its true limit is not measured.

Not tested: that either change reaches 1.0/s. Columns pack4 42/55 and the other recipes should be measured again after a fix.
