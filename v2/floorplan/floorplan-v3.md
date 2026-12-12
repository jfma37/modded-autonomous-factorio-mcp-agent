# Floorplan v2 (offline estimate)

Block areas from areas-v3.json (strip area x built/strip factor).

Layout 269.0 x 227 = 61,063.0 tiles, 3 columns, wall in gap 1 at x = 96 (0 = west edge); machine tiles 6,584 (11% of the bounding box). Power plant 67 x 54 extra.
Item belts between blocks: 87; estimated belt tiles between blocks 8,990; from the wall to blocks 4,689.
Cost function: annealed 32,926 vs naive 3-per-column slice order 115,085 (71% lower).

## Blocks

| Block | Machines | Machine tiles | MW | Est. area | w x h | x, y (top left) |
|---|---|---|---|---|---|---|
| WOOD (col 1) | 53 | 477 | 25.4 | 1008 | 45 x 23 | 6, 2 |
| CAB-P (col 1) | 36 | 144 | 13.0 | 1224 | 50 x 25 | 4, 33 |
| BRD-E (col 1) | 72 | 288 | 25.9 | 1145 | 48 x 24 | 4, 66 |
| BRD-A (col 1) | 212 | 848 | 76.3 | 3243 | 57 x 57 | 0, 98 |
| BEC (col 1) | 91 | 364 | 32.8 | 2063 | 56 x 38 | 0, 163 |
| CRB (col 1) | 23 | 207 | 6.9 | 468 | 31 x 16 | 13, 209 |
| SOL (col 2) | 71 | 484 | 23.2 | 1984 | 63 x 32 | 136, 0 |
| PE (col 2) | 26 | 104 | 9.4 | 430 | 30 x 15 | 152, 40 |
| FIN (col 2) | 8 | 32 | 2.9 | 137 | 17 x 9 | 159, 63 |
| BRD-X (col 2) | 54 | 216 | 19.4 | 890 | 43 x 22 | 146, 80 |
| EC (col 2) | 109 | 436 | 39.2 | 1982 | 63 x 32 | 136, 110 |
| BRD-P (col 2) | 100 | 400 | 36.0 | 1595 | 57 x 29 | 139, 150 |
| CAB-T (col 2) | 90 | 360 | 32.4 | 2385 | 60 x 40 | 138, 187 |
| NIT (col 3) | 27 | 243 | 8.1 | 546 | 24 x 24 | 239, 2 |
| WAF (col 3) | 129 | 1161 | 61.9 | 2574 | 36 x 72 | 233, 34 |
| PLA (col 3) | 32 | 288 | 15.4 | 800 | 35 x 24 | 234, 114 |
| IE (col 3) | 84 | 336 | 30.2 | 1350 | 31 x 45 | 236, 146 |
| GLS (col 3) | 24 | 196 | 7.4 | 442 | 18 x 26 | 242, 199 |

## Belts between blocks

| From | To | Item belts | Centre distance (tiles) | Items /s |
|---|---|---|---|---|
| BEC | BRD-A | 4 | 56 | basic-electronic-components 256 |
| BEC | BRD-E | 6 | 104 | basic-electronic-components 416 |
| BEC | BRD-P | 2 | 156 | basic-electronic-components 128 |
| BEC | BRD-X | 2 | 230 | basic-electronic-components 108 |
| BRD-A | BRD-P | 1 | 177 | advanced-circuit 32 |
| BRD-E | BRD-A | 1 | 48 | electronic-circuit 64 |
| BRD-E | BRD-X | 1 | 152 | electronic-circuit 40 |
| BRD-P | BRD-X | 1 | 74 | processing-unit 6 |
| BRD-P | FIN | 1 | 97 | processing-unit 2 |
| BRD-X | FIN | 1 | 24 | advanced-processing-unit 2 |
| CAB-P | BRD-A | 2 | 81 | copper-cable 128 |
| CAB-P | BRD-E | 5 | 32 | copper-cable 312 |
| CAB-P | PE | 1 | 141 | gilded-copper-cable 72 |
| CAB-T | BEC | 3 | 164 | tinned-copper-cable 182 |
| CAB-T | EC | 5 | 81 | tinned-copper-cable 372 |
| CAB-T | IE | 4 | 122 | tinned-copper-cable 269 |
| CRB | BEC | 2 | 35 | carbon 91 |
| EC | BRD-A | 4 | 140 | electronic-components 256 |
| EC | BRD-P | 4 | 38 | electronic-components 256 |
| EC | BRD-X | 2 | 35 | electronic-components 108 |
| GLS | BRD-P | 1 | 131 | fibreglass-board 32 |
| GLS | BRD-X | 1 | 204 | fibreglass-board 18 |
| IE | BRD-P | 3 | 88 | integrated-electronics 192 |
| IE | BRD-X | 2 | 161 | integrated-electronics 144 |
| NIT | PE | 1 | 117 | silicon-nitride 14 |
| PE | BRD-X | 1 | 44 | processing-electronics 72 |
| PLA | EC | 2 | 84 | plastic-bar 124 |
| PLA | FIN | 1 | 142 | plastic-bar 1 |
| PLA | GLS | 1 | 86 | plastic-bar 25 |
| PLA | IE | 1 | 42 | plastic-bar 67 |
| SOL | BRD-A | 1 | 250 | solder 64 |
| SOL | BRD-E | 2 | 201 | solder 104 |
| SOL | BRD-P | 1 | 148 | solder 64 |
| SOL | BRD-X | 1 | 75 | solder 72 |
| SOL | FIN | 1 | 52 | solder 5 |
| WAF | EC | 4 | 140 | silicon-wafer 248 |
| WAF | IE | 4 | 98 | silicon-wafer 269 |
| WAF | NIT | 1 | 56 | silicon-powder 14 |
| WAF | PE | 2 | 106 | silicon-wafer 86 |
| WOOD | BRD-A | 2 | 113 | resin 32; wood 32 |
| WOOD | BRD-E | 1 | 64 | wood 52 |
| WOOD | SOL | 1 | 142 | resin 62 |

## Boundary supply per block

| Block | Item belts | Fluid lines | Items |
|---|---|---|---|
| BRD-A | 3 | 1 | aluminium-plate 64; tin-plate 64; copper-plate 64; ferric-chloride-solution 320 |
| BRD-E | 2 | 0 | iron-plate 104 |
| BRD-P | 3 | 2 | titanium-plate 32; copper-plate 32; silver-plate 32; sulfuric-acid 40; ferric-chloride-solution 160 |
| BRD-X | 2 | 2 | copper-plate 36; gold-plate 56; ferric-chloride-solution 180; nitric-acid 10 |
| CAB-P | 5 | 0 | copper-plate 253; gold-plate 24 |
| CAB-T | 10 | 0 | tin-plate 274; copper-plate 414 |
| CRB | 1 | 1 | coal 45; water 227 |
| FIN | 1 | 0 | steel-plate 1 |
| GLS | 1 | 0 | quartz 25 |
| IE | 0 | 1 | sulfuric-acid 336 |
| NIT | 0 | 1 | nitrogen 180 |
| PE | 0 | 1 | sulfuric-acid 144 |
| PLA | 0 | 2 | petroleum-gas 2172; chlorine 1086 |
| SOL | 5 | 0 | tin-plate 202; copper-plate 22; silver-plate 22 |
| WAF | 2 | 0 | silicon-plate 90 |
| WOOD | 0 | 1 | heavy-oil 889 |

## Fluid supply segments (wall to block, estimate; one line carries up to 2172.0 /s, tested up to 185 fluid boxes per segment)

| Fluid | Block | Rate /s | Tiles | Plain pipe | Pipe-to-ground chain (fluid boxes) |
|---|---|---|---|---|---|
| bob-ferric-chloride-solution | BRD-A | 320.0 | 125 | ok | 10 (ok) |
| sulfuric-acid | BRD-P | 40.0 | 128 | ok | 10 (ok) |
| bob-ferric-chloride-solution | BRD-P | 160.0 | 128 | ok | 10 (ok) |
| bob-ferric-chloride-solution | BRD-X | 180.0 | 128 | ok | 10 (ok) |
| bob-nitric-acid | BRD-X | 10.0 | 128 | ok | 10 (ok) |
| water | CRB | 227.0 | 125 | ok | 10 (ok) |
| sulfuric-acid | IE | 336.0 | 211 | too long | 16 (ok) |
| bob-nitrogen | NIT | 180.0 | 211 | too long | 16 (ok) |
| sulfuric-acid | PE | 144.0 | 128 | ok | 10 (ok) |
| petroleum-gas | PLA | 2172.0 | 211 | too long | 16 (ok) |
| bob-chlorine | PLA | 1086.0 | 211 | too long | 16 (ok) |
| heavy-oil | WOOD | 889.0 | 125 | ok | 10 (ok) |
