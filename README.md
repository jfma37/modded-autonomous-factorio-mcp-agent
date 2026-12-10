# Factorio AI Automation: Bob's robot brain 4

A modded Factorio 2.1 factory used as a small, fully measurable model of a manufacturing supply chain. The target is `bob-robot-brain-4` at 1/s; the current step is one module at 0.2/s, to be copied five times.

## Status

| Stage | State |
|---|---|
| Recipe and demand analysis for one 0.2/s module | Done, calculated ([analysis](analysis/upstream-analysis.md)) |
| Smelting (12) and chemical (28) blueprints | Built and measured, each on its own ([milestones](milestones/TIMELINE.md)) |
| Connections from the resource arrays to the smelting and chemical blocks | Built (all 34 ore and 5 fluid inputs, see below) |
| Connections between the smelting and chemical blocks themselves | Built and re-laid as tidy lanes and streets (belts, splitters, pipes and pumps replace the temporary sources; surplus co-products keep a drain, see [plan and layout](analysis/connection-plan.md)) |
| Real resource extraction (mining, pumping) | Built and measured: 11 ore arrays (792 drills), water (192 pumps) and crude oil (64 pumpjacks) feed all 34 ore and 5 fluid inputs ([milestone 41](milestones/41-resource-gathering/kpi.md), [method](blueprints/resource-gathering/README.md)) |
| Component blueprints and final assembly | Not built |
| End-to-end 0.2/s, then 1.0/s | Not measured |

Raw inputs (ores, water, crude oil) now come from real mining and pumping arrays on infinite patches; the intermediate products now travel between the blocks, while the products for the component blueprints and the surplus co-products still end in void sinks and drains. The measured rates show what each block can do, not what the connected chain delivers.

Totals for the 40 built blocks: 678 production machines, 1,215 inserters, 3,058 belt entities, 2,638 pipe and pump entities, 22,644 tiles² (sum of each block's bounding box) and 597 MW rated maximum power.

## How the process works

The blueprint designs and machine ratios are the project owner's. An AI agent (Claude) reads them, calculates, builds and measures them, and records the results.

1. **Data.** The game's own recipes and entity sizes are exported to `data/all-items.json`, so no name or ratio is guessed.
2. **Read.** Blueprint strings are decoded into JSON: machines, recipes, belts, pipes, inserter pickup and drop vectors.
3. **Calculate.** Output and input rates per blueprint, then the demand of the whole chain.
4. **Validate offline.** A Python script checks unknown entities, overlaps, inserter endpoints and loader orientation. It does not yet check belt or pipe connectivity.
5. **Build.** A small bridge mod places the blueprint in one headless test world, controlled over a local connection (RCON).
6. **Measure and accept.** After 120 s of game time to warm up, finished crafts are counted over a 60 s window. The block is accepted only if it is fully powered, has no validator errors and reaches its target (0.5% tolerance).
7. **Record.** The world is saved under the blueprint's name, and the blueprint plus its KPIs are committed to `milestones/`.

## The calculations

**Capacity of one block**

```
rate = machines × crafting speed ÷ recipe time × output per craft × (1 + productivity)
```

Iron plates: 28 furnaces × 4 ÷ 3.2 s × 1 = **35.0/s**. Measured: 34.99/s.

**Demand through the chain.** An item's total demand is what the components take directly plus what other upstream steps consume. This is a bill-of-materials explosion, as in material requirements planning (MRP). Tin plates are needed at 67.6/s directly, but solder plate production also uses tin, so the real figure is 85.6/s.

**Blocks needed and utilisation**

```
copies needed = total demand ÷ capacity of one block     (build: rounded up)
```

For copper plates from ore, one module needs 0.73 of a block, so one block runs at 73%. Five modules need 3.66, so four blocks. Rounding up once for the whole factory can need fewer blocks than rounding up in each module.

**Transport capacity.** A line's output is the smaller of what its machines make and what its belts carry. One Ultimate belt carries 75 items/s:

| Block | Machine capacity | Measured | What it shows |
|---|---|---|---|
| Copper plates from ore | 172.5/s | 172.7/s | Output is split over several belts |
| Solder plates | 75.4/s | 70.8/s | One output belt; the last furnaces wait |
| Salt | 96.0/s | 74.8/s | One output belt caps the block |

For these last two, the acceptance target was set to what the design delivers, not to machine capacity. Solder plates still cover the 49.4/s one module needs, and salt is needed at about 0.44 of a block.

## Lessons so far

- **Capacity on paper is not throughput.** By machine count, salt should make 96/s; the measurement showed 74.8/s. The constraint was transport, not production.
- **Measure, do not only calculate.** Most blocks matched the calculation within 1%, which is what makes the exceptions informative.
- **Demand is more than the final recipe.** Intermediate steps consume each other's output, and some by-products feed other processes (cobalt oxide from copper smelting goes into sodium cobaltate), so the chain is a network rather than a tree.
- **Utilisation differs widely.** For one module it ranges from about 2% (hydrogen peroxide) to 100% (copper from oxide), so copying a whole module five times is simple but not the cheapest plan.
- **Power and space are real constraints.** Electrolysis blocks use far more power per machine than smelting; water electrolysis alone is rated near 100 MW.
- **Verified names and data matter.** In-game names differ from internal IDs (Solder plate is `bob-solder-alloy`), and one wrong assumption can send a calculation to the wrong recipe.
- **Make progress reproducible.** A named save and a committed KPI record per block give a timeline that can be checked later.

## Real-world applications

| In this project | Supply chain and operations | Operations research | Business intelligence |
|---|---|---|---|
| Recipe chain and total demand | MRP, bill of materials, sourcing | Input-output models, network flows | Demand drill-down per material |
| Copies needed per block | Capacity planning, number of lines or shifts | Integer programming (whole machines) | Utilisation per resource |
| Belt-limited blocks | Dock, conveyor or fleet constraints | Bottleneck analysis, theory of constraints | Planned versus actual alerts |
| Ore versus oxide copper routes | Make-or-buy, alternative suppliers | Linear programming over the product mix | Scenario comparison |
| Footprint, belt length, power | Facility layout, intralogistics, energy cost | Facility layout and multi-objective optimisation | Cost per unit of output |
| Gate before a milestone | Production ramp-up and acceptance testing | Simulation-based validation | One trusted source of KPIs |

**Limits of the analogy.** The game is deterministic: no breakdowns, quality losses, demand uncertainty, lead times, inventory cost or prices, and test inputs are unlimited. Results show the structure of a problem, not figures that transfer to a real plant. The formal optimisation (linear or integer programming, layout search) and a BI dashboard are possible next steps and have not been built.

## Architecture

```
Claude (cloud)              Author's PC
  reads data, calculates      Remote Control session
  writes reports      <-->    MCP server (about 10 tools, no movement, mining or crafting)
                              RCON on localhost
                              Factorio 2.1.25 headless server + tesi-bridge mod
                              world: factorio-testworld (Editor Extensions test world)
```

Only two things cross between the halves: blueprint data going to the game and measured numbers coming back. The bridge mod turns a few fixed commands (clear an area, place sources, import a blueprint, read back what was built, measure output, report machine status, place and check power, save) into short JSON replies, so the agent never has to type long game console commands.

Power comes only from infinity substations wired into one network with a single infinity accumulator, so an unpowered machine is visible in the status check and blocks acceptance.

## By-products and sinks

Every by-product has a use or a sink, because a blocked output stops the machines behind it.

- Light oil is a fluid and goes to the flare stacks already in the carbon dioxide oil processing blueprint.
- Ammonium chloride and sodium cobaltate are items. Their output belt ends in a loader that matches the belt tier (`mdrn-ultimate-loader`, 75 items/s) feeding a Void Chest (`void-chest`).
- A loader cannot move fluids, so a fluid needs its own sink; `void-pipe` only works when placed by hand, which is why it is not used.

## Repository

| Folder | What is in it |
|---|---|
| `blueprints/components/` | Component blueprint book |
| `blueprints/intermediates/` | Smelting and chemicals blueprint books |
| `blueprints/resource-gathering/` | Ore drilling blueprint: a realistic resource supply, to be used instead of infinity chests |
| `data/` | `all-items.json` (recipe and item export), its index, the factory planner export |
| `analysis/` | Calculation reports |
| `milestones/` | One folder per accepted block (blueprint, KPIs) and `TIMELINE.md` |
| `agent/` | `tesi-bridge` mod, MCP server, offline validator, tools, tests, [workflow notes](agent/docs/workflow.md) |

## Running it

On a machine that has the local `factorio-test/` game copy, from `agent/tools/`:

- `start-server.cmd`, then `play.cmd`
- `save-now.cmd` saves without stopping
- `stop-server.cmd` saves and quits

> **Steam:** keeping Steam open is preferred, but not required. `play.cmd` joins under one fixed player name taken from `config/player-name.txt` (written into the client's `player-data.json`) and stops the game from relaunching through the Steam install. So joining with Steam closed gives you the same character, inventory and editor mode, and the world is not affected, because it lives in the server's save. If `config/player-name.txt` is missing, `play.cmd` warns and the client joins under whatever name Steam gives it; without Steam running that creates a new, empty character, so in that case keep Steam open.

Record a finished block with `python agent/tools/testworld.py complete-milestone` (see the workflow notes).
