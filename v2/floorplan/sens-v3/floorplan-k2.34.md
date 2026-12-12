# Floorplan v2 (offline estimate)

Block areas from sens-v3/areas-k2.34.json (strip area x built/strip factor).

Layout 313.5 x 287 = 89,974.5 tiles, 3 columns, wall in gap 2 at x = 192 (0 = west edge); machine tiles 6,584 (7% of the bounding box). Power plant 67 x 54 extra.
Item belts between blocks: 87; estimated belt tiles between blocks 11,337; from the wall to blocks 5,497.
Cost function: annealed 44,933 vs naive 3-per-column slice order 120,006 (63% lower).

## Blocks

| Block | Machines | Machine tiles | MW | Est. area | w x h | x, y (top left) |
|---|---|---|---|---|---|---|
| PLA (col 1) | 32 | 288 | 15.4 | 1797 | 52 x 35 | 0, 2 |
| WAF (col 1) | 129 | 1161 | 61.9 | 2574 | 51 x 51 | 0, 46 |
| IE (col 1) | 84 | 336 | 30.2 | 2677 | 52 x 52 | 0, 104 |
| GLS (col 1) | 24 | 196 | 7.4 | 1016 | 40 x 27 | 6, 164 |
| PE (col 1) | 26 | 104 | 9.4 | 852 | 36 x 24 | 8, 200 |
| FIN (col 1) | 8 | 32 | 2.9 | 271 | 21 x 14 | 16, 232 |
| NIT (col 1) | 27 | 243 | 8.1 | 1376 | 46 x 31 | 3, 254 |
| CRB (col 2) | 23 | 207 | 6.9 | 1179 | 49 x 25 | 96, 0 |
| EC (col 2) | 109 | 436 | 39.2 | 3931 | 63 x 63 | 88, 33 |
| CAB-T (col 2) | 90 | 360 | 32.4 | 2385 | 60 x 40 | 90, 104 |
| BRD-P (col 2) | 100 | 400 | 36.0 | 3164 | 57 x 57 | 92, 152 |
| BRD-X (col 2) | 54 | 216 | 19.4 | 1764 | 60 x 30 | 90, 217 |
| SOL (col 2) | 71 | 484 | 23.2 | 1984 | 63 x 32 | 88, 255 |
| WOOD (col 3) | 53 | 477 | 25.4 | 2745 | 75 x 38 | 236, 7 |
| BRD-A (col 3) | 212 | 848 | 76.3 | 6430 | 81 x 81 | 232, 53 |
| BEC (col 3) | 91 | 364 | 32.8 | 4090 | 79 x 53 | 234, 142 |
| BRD-E (col 3) | 72 | 288 | 25.9 | 2270 | 68 x 34 | 239, 203 |
| CAB-P (col 3) | 36 | 144 | 13.0 | 1224 | 35 x 35 | 256, 245 |

## Belts between blocks

| From | To | Item belts | Centre distance (tiles) | Items /s |
|---|---|---|---|---|
| BEC | BRD-A | 4 | 75 | basic-electronic-components 256 |
| BEC | BRD-E | 6 | 52 | basic-electronic-components 416 |
| BEC | BRD-P | 2 | 165 | basic-electronic-components 128 |
| BEC | BRD-X | 2 | 216 | basic-electronic-components 108 |
| BRD-A | BRD-P | 1 | 240 | advanced-circuit 32 |
| BRD-E | BRD-A | 1 | 126 | electronic-circuit 64 |
| BRD-E | BRD-X | 1 | 165 | electronic-circuit 40 |
| BRD-P | BRD-X | 1 | 52 | processing-unit 6 |
| BRD-P | FIN | 1 | 152 | processing-unit 2 |
| BRD-X | FIN | 1 | 100 | advanced-processing-unit 2 |
| CAB-P | BRD-A | 2 | 169 | copper-cable 128 |
| CAB-P | BRD-E | 5 | 42 | copper-cable 312 |
| CAB-P | PE | 1 | 298 | gilded-copper-cable 72 |
| CAB-T | BEC | 3 | 198 | tinned-copper-cable 182 |
| CAB-T | EC | 5 | 60 | tinned-copper-cable 372 |
| CAB-T | IE | 4 | 100 | tinned-copper-cable 269 |
| CRB | BEC | 2 | 309 | carbon 91 |
| EC | BRD-A | 4 | 182 | electronic-components 256 |
| EC | BRD-P | 4 | 116 | electronic-components 256 |
| EC | BRD-X | 2 | 168 | electronic-components 108 |
| GLS | BRD-P | 1 | 96 | fibreglass-board 32 |
| GLS | BRD-X | 1 | 148 | fibreglass-board 18 |
| IE | BRD-P | 3 | 144 | integrated-electronics 192 |
| IE | BRD-X | 2 | 196 | integrated-electronics 144 |
| NIT | PE | 1 | 58 | silicon-nitride 14 |
| PE | BRD-X | 1 | 114 | processing-electronics 72 |
| PLA | EC | 2 | 138 | plastic-bar 124 |
| PLA | FIN | 1 | 218 | plastic-bar 1 |
| PLA | GLS | 1 | 158 | plastic-bar 25 |
| PLA | IE | 1 | 110 | plastic-bar 67 |
| SOL | BRD-A | 1 | 330 | solder 64 |
| SOL | BRD-E | 2 | 204 | solder 104 |
| SOL | BRD-P | 1 | 90 | solder 64 |
| SOL | BRD-X | 1 | 39 | solder 72 |
| SOL | FIN | 1 | 126 | solder 5 |
| WAF | EC | 4 | 100 | silicon-wafer 248 |
| WAF | IE | 4 | 60 | silicon-wafer 269 |
| WAF | NIT | 1 | 198 | silicon-powder 14 |
| WAF | PE | 2 | 140 | silicon-wafer 86 |
| WOOD | BRD-A | 2 | 68 | resin 32; wood 32 |
| WOOD | BRD-E | 1 | 194 | wood 52 |
| WOOD | SOL | 1 | 398 | resin 62 |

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
| bob-ferric-chloride-solution | BRD-A | 320.0 | 153 | ok | 12 (ok) |
| sulfuric-acid | BRD-P | 40.0 | 144 | ok | 12 (ok) |
| bob-ferric-chloride-solution | BRD-P | 160.0 | 144 | ok | 12 (ok) |
| bob-ferric-chloride-solution | BRD-X | 180.0 | 144 | ok | 12 (ok) |
| bob-nitric-acid | BRD-X | 10.0 | 144 | ok | 12 (ok) |
| water | CRB | 227.0 | 144 | ok | 12 (ok) |
| sulfuric-acid | IE | 336.0 | 238 | too long | 18 (ok) |
| bob-nitrogen | NIT | 180.0 | 238 | too long | 18 (ok) |
| sulfuric-acid | PE | 144.0 | 238 | too long | 18 (ok) |
| petroleum-gas | PLA | 2172.0 | 238 | too long | 18 (ok) |
| bob-chlorine | PLA | 1086.0 | 238 | too long | 18 (ok) |
| heavy-oil | WOOD | 889.0 | 153 | ok | 12 (ok) |
