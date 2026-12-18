# Fewer undergrounds and compaction: findings (offline, 2026-12-18)

## Where the undergrounds are (`v2/assembly/ug_audit.py`)

| Build | Underground pairs | Mean jump | Pairs over nothing | Tiles under ground (free / occupied) |
|---|---|---|---|---|
| Factory (balancer build, tested) | 1,188 | 17.3 tiles | 13 | 20,582 (10,888 free) |
| Stage 2 (overflow build) | 2,070 | 17.6 tiles | 27 | 36,350 (19,913 free) |

Almost every jump crosses 2 to 5 other belts or pipes at once (factory: 281 pairs cross one thing, 247 two, 223 three, 185 four, 239 five or more). Over half of the tiles under ground are free: the router takes long jumps because under the congestion pricing a jump costs about the same as the surface.

Consequence: the number of underground **ends** only drops if belts cross less often. Splitting a long jump into short hops would add ends.

## What was tried

1. **Distributor outputs in consumer order** (equal-rate outputs swapped so the belts leave in west-to-east order): 0 changes. Outputs with equal rates are already in order. The 292 remaining inversions are between outputs of different rates, which would need the distributor designs regenerated in placed order. That is at most about 6% of the 4,947 crossing pairs.
2. **Block order within each band** (exhaustive per band, crossing estimate from port positions): estimated crossings 8,236 to 5,439 (-34%), belt length -5%, same area. The real routing **did not follow**: underground pairs 1,123 to 1,174 (+4.5%), and 4 tiles stayed over-used (the solder distributor's adjacent outputs again). Not kept.
3. **Trim pass** (`v2/assembly/trim_ug.py`, after routing): each jump starts at the last free tile before the first thing it crosses and ends at the first free tile after the last one. The freed tiles become straight surface belts, but only where no other belt, exit, splitter or loader points into them from the side, and never with a belt pushing into a moved exit from behind. Factory: 824 of 1,188 jumps shortened, 4,339 tiles back on the surface (-21% under ground). Stage 2: 1,398 jumps, 7,997 tiles (-22%). 0 new validate, connect or pairing errors. Ends unchanged.

## Proposal

- Apply the trim pass to the final export only, after the two pending game runs, so that those runs test one change each. Lanes and throughput are the same on a straight surface belt as under ground.
- Real end reduction needs fewer crossings by design: bus-style channels (all belts of one item family on one side of the channel), or distributors regenerated in placed consumer order. Either changes the hand-over layer, so each needs a factory game run. That is a separate, larger step, and Joseph should decide whether it is worth it for the thesis.
- Compaction: channel 10 and side-gap 3 are already the tightest settings that route (side-gap 3 failed 4 times on the +31 machine variant, side-gap 4 routed). No further compaction without a router change.
