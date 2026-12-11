# Milestone 91: green circuit chain fixes and oxygen drain fix

| KPI | Value |
|---|---|
| Kind | green circuit chain fixes and an oxygen drain fix (checked in game) |
| Entities placed | 9 x bob-ultimate-splitter, 8 x bob-express-inserter, 2 x bob-ultimate-transport-belt, 2 x long-fast-inserter |
| Entities removed | 31 |
| electronic circuit board | 8 input inserters that take basic electronic components -> bob-express-inserter at the same positions and vectors (a fast inserter moved at most 13.8/s; the machine needs 16/s at full speed); the two basic electronic component lines x453 and x454 linked by a splitter at (453..454,232), so the row 236 line no longer runs full while the row 244 line runs short |
| copper cable | 8 splitters at rows -9..-6 balance the five copper cable output columns x306..310: before, each column carried only its own producer row, so the column of the basic circuit boards and the tinned rows ran short while the advanced circuit column backed up |
| copper plate | 16 tin plates had reached the end of the copper plate belt at (300..303,-18) and blocked it; the last copper cable machine (304,-20) had no plate 100% of the time. Removed by script; they did not come back |
| advanced processing board | the third machine of each row (x 471) dropped its boards on a one-tile stub belt that side-loaded the output row; the stubs at (473,383) and (473,394) are removed and the two long inserters at (472.5,386.5) and (472.5,397.5) drop on the output rows 382/393 directly, the same fix as in the fixed blueprint book |
| oxygen drain | the infinity pipe at (75.5,342.5) on the nitrogen oxygen line had the level 50, which the game reads as 5000%, so it never drained; the four 100,000-unit oxygen tanks filled over hours of play and then the nitrogen plants stopped, ammonia stopped, hydrogen backed up and stopped calcium chloride, and silicon plates, wafers, integrated electronics, processing units and robot brain 4 (0.17/s) followed. Set to 0.2 (20%) like the other drains |
| validation | 0 collisions, no inserter lost its pickup or drop, the 10 new inserters checked in game (names, vectors, power) |
| tinned cable | the splitter at (306..307,21) that balances tinned rows A and B now gives output priority to its east output x307, the trunk x347 to the basic electronic components and the electronic components rows 24/32 (they waited for tinned cable 58-99% of the time); the west output x334 also gets the spare of row C. Splitter setting only, no entity placed |
| component area | 257 electronics machine 3, 29 assembling machine 6; inserters 444 fast, 532 long fast, 51 express, 14 long express; 17,074 belts, 632 undergrounds, 147 splitters; 21,926 occupied tiles, box x 280..642, y -42..421 |
| next limit | processing unit waits for processing boards 15%, processing boards for electronic components 14%, electronic components for tinned cable 17%, tinned rows A/B for copper cable 31%: one cable belt per tinned row (about 68/s for 5 machines) and the x347 tinned trunk at its belt limit |
| measured d5 (after milestone 90 and fix 1, 1367 game s) | robot brain 4 0.22/s; electronic circuit 21.9 (need 20.8); the 4 electronic circuit machines waited for boards 30%, the advanced processing units for electronic circuits 42% |
| measured d6 (after the cable balancer, 1363 game s) | robot brain 4 0.17/s: the full oxygen tanks had stopped nitrogen, ammonia and calcium chloride; silicon wafers 96.8 (need 120.6) |
| measured d7 (after the oxygen drain fix, 1346 game s) | robot brain 4 0.20/s; wafers 129.3, electronic circuit 21.2 with its outputs full 31% |
| measured d8 (after the tinned splitter priority, 1327 game s) | robot brain 4 0.21/s (production statistics 0.212); advanced processing unit 0.42, processing unit 1.69, processing board 6.78, electronic components 131.4, tinned cable 174.2, copper cable 281.1, electronic circuit 22.05 (4 machines, cap 32/s = 154% of need, outputs full 29%) |
| Save | `factorio-testworld-green circuit chain fixes and oxygen drain fix` |
