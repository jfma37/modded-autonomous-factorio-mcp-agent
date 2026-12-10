# Milestone 86: lane doublers on tinned and copper cable, void chests for sodium hydroxide, balancing splitters

| KPI | Value |
|---|---|
| Kind | routing, items checked arriving in game |
| Entities | 7 x bob-ultimate-splitter, 60 x bob-ultimate-transport-belt, 10 x bob-ultimate-underground-belt |
| links | lane doubler (splitter plus two side-loads) on the 2 tinned cable lines and the 3 copper cable lines, so both lanes are full at the ports; 2 balancing splitters on the electronic components trunks at (373,53) and (371,55); 2 infinity chests with fast inserters at (38,87) and (52,87) void the sodium hydroxide by-product that had backed up, stopped the electrolysers, then chlorine and plastic |
| measured | 0.072 robot brain 4 per second over 1173 game seconds, 739 made |
| finding | each producer output belt carries one lane only (37.5/s); tinned cable has 2 output belts = 75/s cap against 164.5/s needed, copper cable 3 = 112/s against 267/s, so the module is capped near 0.09/s until producers put items on both lanes or get more output belts; lane doublers spread items over both lanes but cannot add throughput |
| Save | `factorio-testworld-lane doublers on tinned and copper cable- void chests for sodium hydroxide- balancing splitters` |
