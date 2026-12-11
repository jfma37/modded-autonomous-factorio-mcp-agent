# Milestone 92: 810 MW coal power plant and copper cable fixes

| KPI | Value |
|---|---|
| Kind | 810 MW coal power plant (Joseph's blueprint, fixed copy) and copper cable fixes (checked in game) |
| Entities placed | 355 x pipe, 345 x bob-ultimate-transport-belt, 92 x pipe-to-ground, 90 x bob-steam-turbine-3, 90 x bob-boiler-5, 90 x fast-inserter, 15 x bob-express-inserter, 12 x bob-substation-4, 12 x offshore-pump, 8 x bob-ultimate-underground-belt, 3 x bob-ultimate-splitter |
| Entities removed | 14 |
| power plant | blueprints/power/810MW steam turbines (fixed).txt placed at offset (-615,-966): x -636..-570, y -397..-344; 90 bob-boiler-5, 90 bob-steam-turbine-3, 90 fast inserters, 12 bob-substation-4 on the factory network |
| water | one painted 10x10 block (49 water tiles, 12 offshore pumps, 14,400/s) at x -608..-598, y -412..-402, header pipe y -398 to the two inlets |
| coal | the three coal collector belts that ended at x -585 (rows y -304/-305/-306) extended north to the three coal inputs (x -625, -603, -581, y -344); 186 belts |
| infinity accumulator | primary output -> tertiary output at (3,1), same settings: the turbines supply the factory, the accumulator only covers a shortfall |
| copper cable lanes | 5 bob-express-inserter at (303.5, row) dropping on the right lane for the x 304 machine of each cable row; 10 fast output inserters of rows -14/-8 -> bob-express-inserter, same vectors |
| copper plate | free north output of the plate splitter (272,-22..-21): belts y -23, x 287 (underground under y -21), splitter facing south at (287..288,-16), output priority east |
| basic circuit board cable | splitter on the y 11 advanced circuit cable trunk at x 450 (priority y 11), branch y 12 / x 452, merge splitter facing south at (452..453,16) (priority x 453) |
| CO2 drain | infinity pipe (109.5,406.5) at most 0.2 -> 0.6 |
| Save | `factorio-testworld-810 MW coal power plant and copper cable fixes` |
