### Who did what for the 0.2/s factory

| Work | Done by | Could I do it alone? |
|---|---|---|
| Recipe plan (Factory Planner, 1/s) | Joseph | Yes. I worked out every ratio again from the game's recipe data (`analysis/upstream-analysis.md`, the ratio audit of milestone 89). |
| Design of the 69 blocks: 12 smelting, 28 chemicals, 26 component blueprints, ore drilling, water and crude oil arrays | Joseph | Partly. I checked and fixed his designs (57 defects in the component book today: one missing belt, two wrong drops, 52 output belts filled on one lane only, two side-loads). I have not designed a production block from scratch in this project, so I cannot prove I would match his compact layouts. |
| How the world is set up: infinite ore patches, creative speed modules in the drills, Editor Extensions power, sinks for by-products | Joseph | No. These are his choices of method. I would ask, not pick. |
| Layout rules: spacing between blocks, rows, tidy streets and lanes, splitter taps, no path-search routing | Joseph, after he rejected two of my routing approaches (a path-search layout and a north bus) | Yes, now that the rules are written down. |
| Placing every block (79: 40 upstream, 26 component, 13 extraction arrays) and its power | Me, by script over the server console | Yes. |
| Connections: about 16,500 entities from the arrays to the blocks, 9,662 between the 40 upstream blocks, about 21,000 placed in the component area (some later replaced) | Me | Yes. |
| Measuring every block and the whole chain, finding and fixing what limits it (milestones 85 to 91) | Me | Yes, with one limit: I see the game only through data, not pictures. |
| Approvals: pushing to main, re-aiming his inserters (milestone 87), changing research, today's permission to fix his blueprints | Joseph | No. These are his decisions. |

Of the {ENT_WORLD} entities in the world, {ENT_BP} ({BP_PCT}%) come from his blueprints. The other {MY_PCT}% are connections, power and fixes that I designed and placed. All of them were placed by my scripts.

### Where I needed him, and why

- **Taste and layout.** I have no picture of the factory. His corrections, sometimes from screenshots, gave the rules that make it tidy: rows, gaps, streets, no chained undergrounds, splitters instead of lane merges. The lane merges were my mistake (milestones 85 and 86). He asked for them to go, and I replaced them in milestone 90.
- **Method choices.** Which shortcuts are allowed (infinite ore, infinity power, creative modules, sinks for by-products) is up to him.
- **Approvals.** Pushing to GitHub, touching folders outside the project, changing his designs. In auto mode a few commands also have to be checked again before they run.
- **Mod limits I worked around alone:**
  - A `void-pipe` placed by script does not void, so I use infinity-pipe drains.
  - Importing a blueprint by script does not fill its module requests, so I put the modules in by script. The 792 leftover request markers are harmless.
- **Mistakes only measurement catches.** Today robot brain 4 fell to 0.17/s. One oxygen drain had its level set to 50, which the game reads as 5000%, so it never drained, and over hours of play the four 100,000-unit oxygen tanks filled up. Then the nitrogen plants stopped, ammonia stopped, hydrogen backed up, calcium chloride stopped, and the silicon plates and wafers starved. I found and fixed it from the data, without him. But it shows that a factory of this size needs long measurements, not just a check after building.

### My estimate

- **0.2/s.**
  - **Completion:** 100% of the blocks, machines and connections are built. Robot brain 4 is measured above.
  - **If I rebuilt it from his books and plan:** about **95%** of the work needs nobody, because his rules are now written down. The other 5% is his approvals and choices of method.
  - **If I had to design the 66 production blocks myself:** about **70%**. I expect it would work, but it would be my layout, not his, and the block designs hold most of the machine-ratio work.
- **1.0/s.**
  - **Completion:** about **{BLOCKS_PCT}%** of the blocks are built.
  - **The remaining work:** I estimate I can do about **90%** of it alone. It is the same kind of work I have already done: place copies, connect them, measure, fix.
  - **The other 10% needs Joseph:**
    - where the four new modules and the extra upstream copies go on the map (about four times today's area);
    - whether to copy whole modules or share wider trunks;
    - the placement of the new ore and oil arrays in his row order;
    - how to handle by-products at five times the rate;
    - whether to lay a second water pipe line if one line cannot carry five times the flow.
  - **Risks I can measure but not remove:**
    - the server's speed with about four times the entities;
    - the time: the 0.2/s factory took about three days of sessions, and 1.0/s is about four times as much building.
