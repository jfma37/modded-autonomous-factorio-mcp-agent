# Slice flows v2

## Slice to slice (item belts = ceil(rate/75), fluids not counted)

| From | To | Belts | Items |
|---|---|---|---|
| S1 | S5 | 14 | bob-gilded-copper-cable 75.6; bob-tinned-copper-cable 863.5 |
| S1 | S6 | 5 | copper-cable 327.6 |
| S1 | S7 | 2 | copper-cable 134.4 |
| S2 | S6 | 5 | bob-solder 319.2 |
| S2 | S8 | 1 | bob-solder 5.2 |
| S3 | S4 | 1 | bob-silicon-powder 15.1 |
| S3 | S5 | 9 | bob-silicon-wafer 633.4 |
| S4 | S2 | 1 | bob-resin 64.9 |
| S4 | S5 | 6 | bob-silicon-nitride 15.1; carbon 95.3; plastic-bar 200.8 |
| S4 | S6 | 5 | bob-glass 26.2; bob-resin 33.6; plastic-bar 26.2; wood 88.2 |
| S4 | S8 | 1 | plastic-bar 1.1 |
| S5 | S6 | 29 | bob-basic-electronic-components 953.4; bob-electronic-components 651.0; bob-integrated-electronics 352.8; bob-processing-electronics 75.6 |
| S6 | S7 | 5 | cp-advanced-circuit-board 67.2; cp-advanced-processing-board 18.9; cp-electronic-circuit-board 109.2; cp-processing-board 33.6 |
| S7 | S8 | 2 | bob-advanced-processing-unit 2.1; processing-unit 2.1 |

## Boundary to slice

| Item | Type | To | Rate /s | Belts |
|---|---|---|---|---|
| bob-aluminium-plate | item | S7 | 67.2 | 1 |
| bob-chlorine | fluid | S4 | 1140.3 | pipe |
| bob-ferric-chloride-solution | fluid | S6 | 693.0 | pipe |
| bob-gold-plate | item | S1 | 25.2 | 1 |
| bob-gold-plate | item | S6 | 37.8 | 1 |
| bob-gold-plate | item | S7 | 21.0 | 1 |
| bob-nitric-acid | fluid | S7 | 10.5 | pipe |
| bob-nitrogen | fluid | S4 | 189.0 | pipe |
| bob-quartz | item | S4 | 26.2 | 1 |
| bob-silicon-plate | item | S3 | 94.3 | 2 |
| bob-silver-plate | item | S2 | 23.6 | 1 |
| bob-silver-plate | item | S6 | 33.6 | 1 |
| bob-tin-plate | item | S1 | 287.8 | 4 |
| bob-tin-plate | item | S2 | 212.4 | 3 |
| bob-tin-plate | item | S6 | 67.2 | 1 |
| bob-titanium-plate | item | S7 | 33.6 | 1 |
| coal | item | S4 | 47.7 | 1 |
| copper-plate | item | S1 | 700.6 | 10 |
| copper-plate | item | S2 | 23.6 | 1 |
| copper-plate | item | S6 | 138.6 | 2 |
| heavy-oil | fluid | S4 | 933.5 | pipe |
| iron-plate | item | S7 | 109.2 | 2 |
| petroleum-gas | fluid | S4 | 2280.6 | pipe |
| steel-plate | item | S8 | 1.1 | 1 |
| sulfuric-acid | fluid | S5 | 504.0 | pipe |
| sulfuric-acid | fluid | S7 | 42.0 | pipe |
| water | fluid | S4 | 238.3 | pipe |

## Inside a slice (direct handoff, no inter-slice belt)

- S1: copper-cable 939.1
- S2: bob-solder-alloy 259.6
- S4: wood 98.5
- S6: bob-basic-circuit-board 109.2, bob-wooden-board 109.2, bob-circuit-board 67.2, bob-phenolic-board 67.2, bob-fibreglass-board 52.5, bob-superior-circuit-board 33.6, bob-multi-layer-circuit-board 18.9
- S7: electronic-circuit 109.2, advanced-circuit 33.6, processing-unit 6.3
- S8: bob-module-case 1.1
