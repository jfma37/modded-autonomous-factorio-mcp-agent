# Floorplan v2 (offline estimate)

Block areas from sens-v3/areas-k1.0.json (strip area x built/strip factor).

Layout 253.5 x 223 = 56,530.5 tiles, 3 columns, wall in gap 2 at x = 161 (0 = west edge); machine tiles 6,584 (12% of the bounding box). Power plant 67 x 54 extra.
Item belts between blocks: 87; estimated belt tiles between blocks 8,815; from the wall to blocks 4,482.
Cost function: annealed 31,178 vs naive 3-per-column slice order 112,672 (72% lower).

## Blocks

| Block | Machines | Machine tiles | MW | Est. area | w x h | x, y (top left) |
|---|---|---|---|---|---|---|
| PLA (col 1) | 32 | 288 | 15.4 | 768 | 28 x 28 | 4, 0 |
| GLS (col 1) | 24 | 196 | 7.4 | 434 | 30 x 15 | 3, 36 |
| WAF (col 1) | 129 | 1161 | 61.9 | 2574 | 36 x 72 | 0, 59 |
| IE (col 1) | 84 | 336 | 30.2 | 1144 | 34 x 34 | 1, 139 |
| PE (col 1) | 26 | 104 | 9.4 | 364 | 24 x 16 | 6, 181 |
| NIT (col 1) | 27 | 243 | 8.1 | 588 | 35 x 18 | 0, 205 |
| SOL (col 2) | 71 | 484 | 23.2 | 1984 | 45 x 45 | 73, 0 |
| FIN (col 2) | 8 | 32 | 2.9 | 116 | 16 x 8 | 88, 54 |
| EC (col 2) | 109 | 436 | 39.2 | 1680 | 51 x 34 | 70, 70 |
| BRD-P (col 2) | 100 | 400 | 36.0 | 1352 | 52 x 26 | 70, 112 |
| BRD-X (col 2) | 54 | 216 | 19.4 | 754 | 39 x 20 | 76, 146 |
| CAB-T (col 2) | 90 | 360 | 32.4 | 2385 | 49 x 49 | 71, 174 |
| WOOD (col 3) | 53 | 477 | 25.4 | 1173 | 49 x 25 | 202, 2 |
| CRB (col 3) | 23 | 207 | 6.9 | 504 | 28 x 19 | 213, 34 |
| BRD-A (col 3) | 212 | 848 | 76.3 | 2748 | 53 x 53 | 200, 62 |
| BEC (col 3) | 91 | 364 | 32.8 | 1748 | 52 x 35 | 201, 122 |
| BRD-E (col 3) | 72 | 288 | 25.9 | 970 | 45 x 23 | 204, 166 |
| CAB-P (col 3) | 36 | 144 | 13.0 | 1224 | 50 x 25 | 202, 196 |

## Belts between blocks

| From | To | Item belts | Centre distance (tiles) | Items /s |
|---|---|---|---|---|
| BEC | BRD-A | 4 | 52 | basic-electronic-components 256 |
| BEC | BRD-E | 6 | 37 | basic-electronic-components 416 |
| BEC | BRD-P | 2 | 147 | basic-electronic-components 128 |
| BEC | BRD-X | 2 | 147 | basic-electronic-components 108 |
| BRD-A | BRD-P | 1 | 168 | advanced-circuit 32 |
| BRD-E | BRD-A | 1 | 89 | electronic-circuit 64 |
| BRD-E | BRD-X | 1 | 153 | electronic-circuit 40 |
| BRD-P | BRD-X | 1 | 31 | processing-unit 6 |
| BRD-P | FIN | 1 | 67 | processing-unit 2 |
| BRD-X | FIN | 1 | 98 | advanced-processing-unit 2 |
| CAB-P | BRD-A | 2 | 121 | copper-cable 128 |
| CAB-P | BRD-E | 5 | 32 | copper-cable 312 |
| CAB-P | PE | 1 | 229 | gilded-copper-cable 72 |
| CAB-T | BEC | 3 | 190 | tinned-copper-cable 182 |
| CAB-T | EC | 5 | 112 | tinned-copper-cable 372 |
| CAB-T | IE | 4 | 120 | tinned-copper-cable 269 |
| CRB | BEC | 2 | 96 | carbon 91 |
| EC | BRD-A | 4 | 133 | electronic-components 256 |
| EC | BRD-P | 4 | 38 | electronic-components 256 |
| EC | BRD-X | 2 | 69 | electronic-components 108 |
| GLS | BRD-P | 1 | 158 | fibreglass-board 32 |
| GLS | BRD-X | 1 | 190 | fibreglass-board 18 |
| IE | BRD-P | 3 | 109 | integrated-electronics 192 |
| IE | BRD-X | 2 | 78 | integrated-electronics 144 |
| NIT | PE | 1 | 25 | silicon-nitride 14 |
| PE | BRD-X | 1 | 111 | processing-electronics 72 |
| PLA | EC | 2 | 150 | plastic-bar 124 |
| PLA | FIN | 1 | 121 | plastic-bar 1 |
| PLA | GLS | 1 | 30 | plastic-bar 25 |
| PLA | IE | 1 | 142 | plastic-bar 67 |
| SOL | BRD-A | 1 | 196 | solder 64 |
| SOL | BRD-E | 2 | 286 | solder 104 |
| SOL | BRD-P | 1 | 102 | solder 64 |
| SOL | BRD-X | 1 | 132 | solder 72 |
| SOL | FIN | 1 | 34 | solder 5 |
| WAF | EC | 4 | 86 | silicon-wafer 248 |
| WAF | IE | 4 | 61 | silicon-wafer 269 |
| WAF | NIT | 1 | 119 | silicon-powder 14 |
| WAF | PE | 2 | 94 | silicon-wafer 86 |
| WOOD | BRD-A | 2 | 74 | resin 32; wood 32 |
| WOOD | BRD-E | 1 | 163 | wood 52 |
| WOOD | SOL | 1 | 140 | resin 62 |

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
| bob-ferric-chloride-solution | BRD-A | 320.0 | 122 | ok | 10 (ok) |
| sulfuric-acid | BRD-P | 40.0 | 121 | ok | 10 (ok) |
| bob-ferric-chloride-solution | BRD-P | 160.0 | 121 | ok | 10 (ok) |
| bob-ferric-chloride-solution | BRD-X | 180.0 | 121 | ok | 10 (ok) |
| bob-nitric-acid | BRD-X | 10.0 | 121 | ok | 10 (ok) |
| water | CRB | 227.0 | 122 | ok | 10 (ok) |
| sulfuric-acid | IE | 336.0 | 199 | too long | 16 (ok) |
| bob-nitrogen | NIT | 180.0 | 199 | too long | 16 (ok) |
| sulfuric-acid | PE | 144.0 | 199 | too long | 16 (ok) |
| petroleum-gas | PLA | 2172.0 | 199 | too long | 16 (ok) |
| bob-chlorine | PLA | 1086.0 | 199 | too long | 16 (ok) |
| heavy-oil | WOOD | 889.0 | 122 | ok | 10 (ok) |
