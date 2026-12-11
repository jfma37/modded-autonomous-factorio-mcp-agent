# Milestone 90: every lane merge replaced by splitter balancing

| KPI | Value |
|---|---|
| Kind | belt balancing (checked in game) |
| Entities placed | 30 x bob-ultimate-transport-belt, 21 x bob-ultimate-splitter, 2 x bob-ultimate-underground-belt |
| Entities removed | 95 |
| found | 34 side-loads in the component area (x 280..700, y -80..480): 8 in the 4 lane doublers of milestone 86, 22 second-producer-belt merges of milestone 85, 3 merges of milestone 89 (integrated electronics rows 116/120, wafer row 129 plus its underground side entry), 2 in the advanced processing board blueprint (row 382/393 drop stubs), 2 in the advanced processing board / processing unit mixed belt at (546,340) |
| lane doublers | removed at copper cable (304,-1), (305,7), (308,20) and tinned cable (310,40): the belt now runs straight; the producer output inserters already fill both lanes (milestone 87) |
| merge splitters | 19 trunk merges rebuilt as splitter merges (the branch runs parallel into the splitter's second input, the second output is left open so everything continues on the trunk, lanes preserved): basic circuit (470,213), electronic circuit board (473,251), advanced circuit (576,283), circuit board (379/383/387,298), advanced circuit board (483/487/491,312), superior board (378,340), processing board (481,357), multi-layer board (366,383), advanced processing board (478,404), processing electronics (366,149), wafer (318,143), integrated electronics (375,111) |
| hand-made merges | integrated electronics x373 and x372 shift east into splitters at (374..375,115) and (374..375,119); wafer x317 into x318 by a splitter at (317..318,128) (the underground side entry removed); basic electronic components x365 into x369 by a splitter at (368..369,14), x367 dips under row 13; electronic components branch x377 runs on the surface to row 70 and merges by a splitter at (378,70..71) |
| kept | the mixed belt at (546,340) carries advanced processing boards on one lane and processing units on the other on purpose; the two drop stubs in the advanced processing board blueprint are fixed with that blueprint |
| validation | 0 collisions, 0 inserters losing their pickup or drop, model deliveries unchanged at need; in game every merge output carries items, no belt stopped |
| Save | `factorio-testworld-every lane merge replaced by splitter balancing` |
