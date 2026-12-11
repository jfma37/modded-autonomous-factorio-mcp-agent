# Milestone 93: lane fixes second tinned feed and CO2 link

| KPI | Value |
|---|---|
| Kind | lane fixes, second tinned cable feed, CO2 link and cobalt oxide overflow (checked in game) |
| Entities placed | 190 x pipe, 46 x bob-ultimate-transport-belt, 5 x fast-inserter, 4 x pipe-to-ground, 4 x bob-ultimate-underground-belt, 1 x bob-express-inserter, 1 x bob-ultimate-splitter, 1 x infinity-chest |
| Entities removed | 6 |
| co2_link | 194 pipes/pipe-to-ground from the limestone CO2 tank farm (5,443) to the soda CO2 network (161,432): one fluid segment |
| tinned_feed | splitter (318,25..26) on the row C tinned line, x319 north, y14 east (undergrounds under x325 and x347), back into x348 and the free input (348,19) of the splitter (347..348,20) |
| oxide_overflow | fast inserter + infinity chest at the end of the x165 oxide line, enabled only when the line is backed up past y413 |
| lanes | 30 drops mirrored (oxide 22, bicarbonate 8; item-filtered inserters, one item per belt), 4 second output inserters + 4 belt tiles (pL4), 1 steel second output inserter |
| removed | 5 entities of the disconnected sodium hydroxide stub (33..37,55) and the belt (318,26) replaced by the splitter |
| books | blueprints/intermediates/* (fixed).txt + CHANGELOG-fixed-intermediates.md, component fixed book L4 (bookfix.py + bookfix_ic.py) |
| Save | `factorio-testworld-lane fixes second tinned feed and CO2 link` |


Correction: I reverted the silver/glass lane change (8 drops) because it deadlocked the shared silver/glass belt at its filter splitter. The save `factorio-testworld-lane fixes second tinned feed and CO2 link-2` is the corrected one; the first save still has the deadlock.
