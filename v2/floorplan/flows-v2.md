# Slice flows v2

## Slice to slice (item belts = ceil(rate/75), fluids not counted)

| From | To | Belts | Items |
|---|---|---|---|
| S1 | S5 | 12 | bob-gilded-copper-cable 72.0; bob-tinned-copper-cable 822.4 |
| S1 | S6 | 5 | copper-cable 312.0 |
| S1 | S7 | 2 | copper-cable 128.0 |
| S2 | S6 | 5 | bob-solder 304.0 |
| S2 | S8 | 1 | bob-solder 5.0 |
| S3 | S4 | 1 | bob-silicon-powder 14.4 |
| S3 | S5 | 9 | bob-silicon-wafer 603.2 |
| S4 | S2 | 1 | bob-resin 61.8 |
| S4 | S5 | 6 | bob-silicon-nitride 14.4; carbon 90.8; plastic-bar 191.2 |
| S4 | S6 | 5 | bob-glass 25.0; bob-resin 32.0; plastic-bar 25.0; wood 84.0 |
| S4 | S8 | 1 | plastic-bar 1.0 |
| S5 | S6 | 28 | bob-basic-electronic-components 908.0; bob-electronic-components 620.0; bob-integrated-electronics 336.0; bob-processing-electronics 72.0 |
| S6 | S7 | 5 | cp-advanced-circuit-board 64.0; cp-advanced-processing-board 18.0; cp-electronic-circuit-board 104.0; cp-processing-board 32.0 |
| S7 | S8 | 2 | bob-advanced-processing-unit 2.0; processing-unit 2.0 |

## Boundary to slice

| Item | Type | To | Rate /s | Belts |
|---|---|---|---|---|
| bob-aluminium-plate | item | S7 | 64.0 | 1 |
| bob-chlorine | fluid | S4 | 1086.0 | pipe |
| bob-ferric-chloride-solution | fluid | S6 | 660.0 | pipe |
| bob-gold-plate | item | S1 | 24.0 | 1 |
| bob-gold-plate | item | S6 | 36.0 | 1 |
| bob-gold-plate | item | S7 | 20.0 | 1 |
| bob-nitric-acid | fluid | S7 | 10.0 | pipe |
| bob-nitrogen | fluid | S4 | 180.0 | pipe |
| bob-quartz | item | S4 | 25.0 | 1 |
| bob-silicon-plate | item | S3 | 89.8 | 2 |
| bob-silver-plate | item | S2 | 22.5 | 1 |
| bob-silver-plate | item | S6 | 32.0 | 1 |
| bob-tin-plate | item | S1 | 274.1 | 4 |
| bob-tin-plate | item | S2 | 202.2 | 3 |
| bob-tin-plate | item | S6 | 64.0 | 1 |
| bob-titanium-plate | item | S7 | 32.0 | 1 |
| coal | item | S4 | 45.4 | 1 |
| copper-plate | item | S1 | 667.2 | 9 |
| copper-plate | item | S2 | 22.5 | 1 |
| copper-plate | item | S6 | 132.0 | 2 |
| heavy-oil | fluid | S4 | 889.0 | pipe |
| iron-plate | item | S7 | 104.0 | 2 |
| petroleum-gas | fluid | S4 | 2172.0 | pipe |
| steel-plate | item | S8 | 1.0 | 1 |
| sulfuric-acid | fluid | S5 | 480.0 | pipe |
| sulfuric-acid | fluid | S7 | 40.0 | pipe |
| water | fluid | S4 | 227.0 | pipe |

## Inside a slice (direct handoff, no inter-slice belt)

- S1: copper-cable 894.4
- S2: bob-solder-alloy 247.2
- S4: wood 93.8
- S6: bob-basic-circuit-board 104.0, bob-wooden-board 104.0, bob-circuit-board 64.0, bob-phenolic-board 64.0, bob-fibreglass-board 50.0, bob-superior-circuit-board 32.0, bob-multi-layer-circuit-board 18.0
- S7: electronic-circuit 104.0, advanced-circuit 32.0, processing-unit 6.0
- S8: bob-module-case 1.0
