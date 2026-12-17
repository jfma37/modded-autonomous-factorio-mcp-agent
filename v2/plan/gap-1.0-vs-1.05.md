# Why the factory delivers about 1.0 /s and not the 1.05 /s it is sized for

Status: **offline analysis of measured data, not confirmed in the game.** Written 2026-12-18. No game run was made for it.

## The observation

Every recipe is sized for 1.05 robot brains /s (5% spare machines). In the game the factory delivered:

| Run | Layout | Output | Machine idle |
|---|---|---|---|
| Run 5 | first layout | 1.000 /s | 5.8% |
| Balancers run 2 | balancer layout | 0.9961 /s | 6.1% |
| Stage 2 run 7 | first layout, fed from ore, water, crude | 1.0047 /s (steady about 1.008) | n/a |

In run 5 all 34 recipes produced between 0.998 and 1.000 times their need at 1.0 /s, and most machines were idle about 4.8% of the time. That is exactly what a system running at 1.0 /s with 1.05 /s of capacity looks like, so **no recipe is saturated**. A machine that limited the output would show about 0% idle. It also means the ceiling is not a single hard cap at 1.0: stage 2 reached 1.008 /s in steady state.

## What the data rules out

- **The output sink.** Robot brains leave through a loader into a void chest (58 /s per loader). It is not a limit at 1 /s.
- **The robot brain machines.** Six machines make up to 1.2 /s and are working 83.3% of the time, starved of ingredients for the other 16.7% (run 5, 16.7% `item_ingredient_shortage`).
- **Lane packers.** Every packer has at least 4% headroom over its 1.05 /s design flow (inserter capacity 7.5 /s each; packers 6 and 9 are the tightest at 1.04 to 1.06 times). They were also measured at 8.5 /s per fast inserter in the factory.
- **Belt capacity.** Distributors and packers carry design flows well below lane limits, except where noted below.

## What the data points to

1. **Zero machine spare on one chain.** The line sheet rounds machine counts up, and for six recipes the rounding gives exactly zero spare capacity over the 1.05 design rate:

   | Recipe | Machines | Spare over 1.05 design |
   |---|---|---|
   | processing-unit | 21 | 0.00% |
   | cp-advanced-circuit-board | 84 | 0.00% |
   | bob-circuit-board | 84 | 0.00% |
   | cp-processing-board | 42 | 0.00% |
   | bob-superior-circuit-board | 42 | 0.00% |
   | bob-glass | 21 | 0.00% |

   Eight more recipes have under 1.2% (tinned cable 0.06%, electronic components 0.06%, copper cable 0.49%, carbon 0.67%, basic electronic components 0.69%, silicon wafer 0.80%, integrated electronics 0.91%, advanced circuit 1.19%). The "5% buffer" is therefore a nominal average: on this chain it is 0 to 1%.
2. **Starvation, not blocking, on that chain.** In run 5 the recipes that idle because of `item_ingredient_shortage` (waiting for input) are processing-unit 4.9%, cp-advanced-circuit-board 4.9%, advanced-circuit 6.0%, bob-advanced-processing-unit 5.9% and the robot brain 16.7%. These are the same branch: circuit board, then cp advanced circuit board, then advanced circuit, then advanced processing unit, then robot brain. Most other recipes idle because their output is full.
3. **Empty feed tiles on that branch.** The belt tile in front of the consumer is empty in 92% of samples for advanced-processing-unit into the robot brain, 74% and 71% for processing-unit into the advanced-processing-unit block, and 34% and 31% for circuit-board and cp-advanced-circuit-board into their packers (run 5 `run.md`, "Distributor outputs"). Meanwhile makers of circuit boards show `full_output`: items are available somewhere but not where they are needed.
4. **The hand-over layer was only proven at 1.0 /s.** The splitter and balancer simulation checks every distributor against 1.0 /s demand (`demand_scale` 0.9524) and accepts 99.5%. For six distributors the producers' full capacity equals the 1.05 /s demand, so there is no supply spare to absorb an uneven split.

## Working hypothesis

The chain from bob-circuit-board to the robot brain has 0 to 1% machine spare and distributors proven only at 1.0 /s. Any small loss (an uneven split, a lane imbalance, inserter waiting) shows up as starvation of the next stage, and the whole network settles where that chain delivers about 1.0 /s. The other machines wait (full output) at the 5% idle that the buffer allows.

This is consistent with all measured numbers but is **not proven**: there is no per-machine probe of the chain in the data, and the balancer layout (0.9961) and stage 2 (1.008) differ from run 5 by about 0.4% in either direction, which a single cause would have to explain.

## How to test it (one game run, about 3 hours of game time)

1. Add machines to the 14 recipes with under 1.2% spare, so each has at least 3% spare over 1.05: 31 machines in total (+2.4% of 1,303 in the line sheet): processing-unit +1, cp-advanced-circuit-board +3, bob-circuit-board +3, cp-processing-board +2, bob-superior-circuit-board +2, bob-glass +1, tinned copper cable +2, electronic components +4, copper cable +3, carbon +1, basic electronic components +3, silicon wafer +3, integrated electronics +2, advanced circuit +1.
2. Regenerate with `linesheet.py --scale 1.05` plus a minimum-spare rule, rebuild the hand-overs and the factory, and check 0 errors.
3. Run the 2-hour whole-chain run. If the hypothesis is right, output rises towards 1.05 /s and idle on the chain drops. If it stays at about 1.0 /s, the cap is in distribution (lane or balancer behaviour), and the next probe is a per-machine status trace on the five recipes of the branch.

Nothing depends on this: the 1.0 /s target is met. The test would show how much of the 5% buffer the design actually delivers.
