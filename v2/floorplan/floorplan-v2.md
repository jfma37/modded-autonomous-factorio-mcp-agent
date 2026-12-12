# Floorplan v2 (offline estimate)

Area factor 7.2 tiles of footprint per machine tile (measured: slice 1a 6.6, slice 1b 8.5). Replace with real bounding boxes as slices are generated.

Layout 334.0 x 292 = 97,528.0 tiles, 3 columns, wall in gap 1 at x = 120 (0 = west edge); machine tiles 6,584 (7% of the bounding box). Power plant 67 x 54 extra.
Item belts between blocks: 87; estimated belt tiles between blocks 10,442; from the wall to blocks 6,058.
Cost function: annealed 47,259 vs naive 3-per-column slice order 129,103 (63% lower).

## Blocks

| Block | Machines | Machine tiles | MW | Est. area | w x h | x, y (top left) |
|---|---|---|---|---|---|---|
| WOOD (col 1) | 53 | 477 | 25.4 | 3434 | 72 x 48 | 4, 0 |
| BRD-A (col 1) | 212 | 848 | 76.3 | 6106 | 79 x 79 | 0, 56 |
| BEC (col 1) | 91 | 364 | 32.8 | 2621 | 73 x 37 | 3, 143 |
| BRD-E (col 1) | 72 | 288 | 25.9 | 2074 | 65 x 33 | 7, 188 |
| CAB-P (col 1) | 36 | 144 | 13.0 | 1037 | 40 x 27 | 20, 229 |
| CRB (col 1) | 23 | 207 | 6.9 | 1490 | 55 x 28 | 12, 264 |
| CAB-T (col 2) | 90 | 360 | 32.4 | 2592 | 72 x 36 | 164, 0 |
| IE (col 2) | 84 | 336 | 30.2 | 2419 | 70 x 35 | 164, 44 |
| EC (col 2) | 109 | 436 | 39.2 | 3139 | 69 x 46 | 165, 88 |
| BRD-P (col 2) | 100 | 400 | 36.0 | 2880 | 76 x 38 | 162, 142 |
| BRD-X (col 2) | 54 | 216 | 19.4 | 1555 | 56 x 28 | 172, 188 |
| FIN (col 2) | 8 | 32 | 2.9 | 230 | 22 x 11 | 188, 224 |
| SOL (col 2) | 71 | 484 | 23.2 | 3485 | 73 x 49 | 163, 242 |
| WAF (col 3) | 129 | 1161 | 61.9 | 8359 | 65 x 130 | 269, 2 |
| PLA (col 3) | 32 | 288 | 15.4 | 2074 | 65 x 33 | 269, 140 |
| GLS (col 3) | 24 | 196 | 7.4 | 1411 | 47 x 31 | 278, 181 |
| PE (col 3) | 26 | 104 | 9.4 | 749 | 39 x 20 | 282, 220 |
| NIT (col 3) | 27 | 243 | 8.1 | 1750 | 42 x 42 | 280, 248 |

## Belts between blocks

| From | To | Item belts | Centre distance (tiles) | Items /s |
|---|---|---|---|---|
| BEC | BRD-A | 4 | 66 | basic-electronic-components 256 |
| BEC | BRD-E | 6 | 43 | basic-electronic-components 416 |
| BEC | BRD-P | 2 | 161 | basic-electronic-components 128 |
| BEC | BRD-X | 2 | 200 | basic-electronic-components 108 |
| BRD-A | BRD-P | 1 | 225 | advanced-circuit 32 |
| BRD-E | BRD-A | 1 | 109 | electronic-circuit 64 |
| BRD-E | BRD-X | 1 | 163 | electronic-circuit 40 |
| BRD-P | BRD-X | 1 | 41 | processing-unit 6 |
| BRD-P | FIN | 1 | 68 | processing-unit 2 |
| BRD-X | FIN | 1 | 28 | advanced-processing-unit 2 |
| CAB-P | BRD-A | 2 | 147 | copper-cable 128 |
| CAB-P | BRD-E | 5 | 38 | copper-cable 312 |
| CAB-P | PE | 1 | 274 | gilded-copper-cable 72 |
| CAB-T | BEC | 3 | 303 | tinned-copper-cable 182 |
| CAB-T | EC | 5 | 92 | tinned-copper-cable 372 |
| CAB-T | IE | 4 | 44 | tinned-copper-cable 269 |
| CRB | BEC | 2 | 116 | carbon 91 |
| EC | BRD-A | 4 | 175 | electronic-components 256 |
| EC | BRD-P | 4 | 50 | electronic-components 256 |
| EC | BRD-X | 2 | 91 | electronic-components 108 |
| GLS | BRD-P | 1 | 138 | fibreglass-board 32 |
| GLS | BRD-X | 1 | 107 | fibreglass-board 18 |
| IE | BRD-P | 3 | 98 | integrated-electronics 192 |
| IE | BRD-X | 2 | 140 | integrated-electronics 144 |
| NIT | PE | 1 | 39 | silicon-nitride 14 |
| PE | BRD-X | 1 | 130 | processing-electronics 72 |
| PLA | EC | 2 | 148 | plastic-bar 124 |
| PLA | FIN | 1 | 174 | plastic-bar 1 |
| PLA | GLS | 1 | 40 | plastic-bar 25 |
| PLA | IE | 1 | 196 | plastic-bar 67 |
| SOL | BRD-A | 1 | 332 | solder 64 |
| SOL | BRD-E | 2 | 222 | solder 104 |
| SOL | BRD-P | 1 | 106 | solder 64 |
| SOL | BRD-X | 1 | 66 | solder 72 |
| SOL | FIN | 1 | 38 | solder 5 |
| WAF | EC | 4 | 146 | silicon-wafer 248 |
| WAF | IE | 4 | 107 | silicon-wafer 269 |
| WAF | NIT | 1 | 202 | silicon-powder 14 |
| WAF | PE | 2 | 163 | silicon-wafer 86 |
| WOOD | BRD-A | 2 | 72 | resin 32; wood 32 |
| WOOD | BRD-E | 1 | 180 | wood 52 |
| WOOD | SOL | 1 | 403 | resin 62 |

## Boundary supply per block

| Block | Item belts | Fluid lines | Items |
|---|---|---|---|
| BRD-A | 3 | 1 | aluminium-plate 64; tin-plate 64; copper-plate 64; ferric-chloride-solution 320 |
| BRD-E | 2 | 0 | iron-plate 104 |
| BRD-P | 3 | 2 | sulfuric-acid 40; titanium-plate 32; copper-plate 32; silver-plate 32; ferric-chloride-solution 160 |
| BRD-X | 3 | 2 | copper-plate 36; ferric-chloride-solution 180; nitric-acid 10; gold-plate 20; gold-plate 36 |
| CAB-P | 5 | 0 | copper-plate 253; gold-plate 24 |
| CAB-T | 10 | 0 | tin-plate 274; copper-plate 414 |
| CRB | 1 | 1 | water 227; coal 45 |
| FIN | 1 | 0 | steel-plate 1 |
| GLS | 1 | 0 | quartz 25 |
| IE | 0 | 1 | sulfuric-acid 336 |
| NIT | 0 | 1 | nitrogen 180 |
| PE | 0 | 1 | sulfuric-acid 144 |
| PLA | 0 | 5 | petroleum-gas 2172; chlorine 1086 |
| SOL | 5 | 0 | tin-plate 202; copper-plate 22; silver-plate 22 |
| WAF | 3 | 0 | silicon-plate 75; silicon-plate 14 |
| WOOD | 0 | 1 | heavy-oil 889 |
