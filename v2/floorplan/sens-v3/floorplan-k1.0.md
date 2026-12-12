# Floorplan v2 (offline estimate)

Block areas from sens-v3/areas-k1.0.json (strip area x built/strip factor).

Layout 304.0 x 190 = 57,760.0 tiles, 4 columns, wall in gap 2 at x = 140 (0 = west edge); machine tiles 6,584 (11% of the bounding box). Power plant 67 x 54 extra.
Item belts between blocks: 87; estimated belt tiles between blocks 8,505; from the wall to blocks 4,554.
Cost function: annealed 31,290 vs naive 3-per-column slice order 112,421 (72% lower).

## Blocks

| Block | Machines | Machine tiles | MW | Est. area | w x h | x, y (top left) |
|---|---|---|---|---|---|---|
| SOL (col 1) | 71 | 484 | 23.2 | 1984 | 32 x 63 | 0, 22 |
| CRB (col 1) | 23 | 207 | 6.9 | 468 | 22 x 22 | 5, 93 |
| WOOD (col 1) | 53 | 477 | 25.4 | 1008 | 23 x 45 | 4, 123 |
| CAB-P (col 2) | 36 | 144 | 13.0 | 1224 | 43 x 29 | 58, 2 |
| BRD-E (col 2) | 72 | 288 | 25.9 | 970 | 39 x 26 | 60, 39 |
| BEC (col 2) | 91 | 364 | 32.8 | 1748 | 42 x 42 | 58, 73 |
| BRD-A (col 2) | 212 | 848 | 76.3 | 2748 | 43 x 65 | 58, 123 |
| FIN (col 3) | 8 | 32 | 2.9 | 116 | 16 x 8 | 201, 2 |
| BRD-X (col 3) | 54 | 216 | 19.4 | 754 | 39 x 20 | 190, 18 |
| IE (col 3) | 84 | 336 | 30.2 | 1144 | 48 x 24 | 185, 46 |
| BRD-P (col 3) | 100 | 400 | 36.0 | 1352 | 52 x 26 | 183, 78 |
| EC (col 3) | 109 | 436 | 39.2 | 1680 | 58 x 29 | 180, 112 |
| CAB-T (col 3) | 90 | 360 | 32.4 | 2385 | 60 x 40 | 179, 148 |
| GLS (col 4) | 24 | 196 | 7.4 | 434 | 18 x 26 | 277, 0 |
| PLA (col 4) | 32 | 288 | 15.4 | 800 | 35 x 24 | 268, 34 |
| PE (col 4) | 26 | 104 | 9.4 | 364 | 24 x 16 | 274, 66 |
| WAF (col 4) | 129 | 1161 | 61.9 | 2574 | 36 x 72 | 268, 90 |
| NIT (col 4) | 27 | 243 | 8.1 | 546 | 29 x 20 | 272, 170 |

## Belts between blocks

| From | To | Item belts | Centre distance (tiles) | Items /s |
|---|---|---|---|---|
| BEC | BRD-A | 4 | 62 | basic-electronic-components 256 |
| BEC | BRD-E | 6 | 42 | basic-electronic-components 416 |
| BEC | BRD-P | 2 | 133 | basic-electronic-components 128 |
| BEC | BRD-X | 2 | 196 | basic-electronic-components 108 |
| BRD-A | BRD-P | 1 | 194 | advanced-circuit 32 |
| BRD-E | BRD-A | 1 | 104 | electronic-circuit 64 |
| BRD-E | BRD-X | 1 | 154 | electronic-circuit 40 |
| BRD-P | BRD-X | 1 | 63 | processing-unit 6 |
| BRD-P | FIN | 1 | 85 | processing-unit 2 |
| BRD-X | FIN | 1 | 22 | advanced-processing-unit 2 |
| CAB-P | BRD-A | 2 | 139 | copper-cable 128 |
| CAB-P | BRD-E | 5 | 36 | copper-cable 312 |
| CAB-P | PE | 1 | 264 | gilded-copper-cable 72 |
| CAB-T | BEC | 3 | 204 | tinned-copper-cable 182 |
| CAB-T | EC | 5 | 42 | tinned-copper-cable 372 |
| CAB-T | IE | 4 | 111 | tinned-copper-cable 269 |
| CRB | BEC | 2 | 74 | carbon 91 |
| EC | BRD-A | 4 | 159 | electronic-components 256 |
| EC | BRD-P | 4 | 36 | electronic-components 256 |
| EC | BRD-X | 2 | 98 | electronic-components 108 |
| GLS | BRD-P | 1 | 154 | fibreglass-board 32 |
| GLS | BRD-X | 1 | 92 | fibreglass-board 18 |
| IE | BRD-P | 3 | 33 | integrated-electronics 192 |
| IE | BRD-X | 2 | 30 | integrated-electronics 144 |
| NIT | PE | 1 | 106 | silicon-nitride 14 |
| PE | BRD-X | 1 | 124 | processing-electronics 72 |
| PLA | EC | 2 | 157 | plastic-bar 124 |
| PLA | FIN | 1 | 118 | plastic-bar 1 |
| PLA | GLS | 1 | 33 | plastic-bar 25 |
| PLA | IE | 1 | 88 | plastic-bar 67 |
| SOL | BRD-A | 1 | 166 | solder 64 |
| SOL | BRD-E | 2 | 65 | solder 104 |
| SOL | BRD-P | 1 | 230 | solder 64 |
| SOL | BRD-X | 1 | 219 | solder 72 |
| SOL | FIN | 1 | 241 | solder 5 |
| WAF | EC | 4 | 77 | silicon-wafer 248 |
| WAF | IE | 4 | 146 | silicon-wafer 269 |
| WAF | NIT | 1 | 54 | silicon-powder 14 |
| WAF | PE | 2 | 52 | silicon-wafer 86 |
| WOOD | BRD-A | 2 | 74 | resin 32; wood 32 |
| WOOD | BRD-E | 1 | 157 | wood 52 |
| WOOD | SOL | 1 | 92 | resin 62 |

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
| bob-ferric-chloride-solution | BRD-A | 320.0 | 108 | ok | 8 (ok) |
| sulfuric-acid | BRD-P | 40.0 | 116 | ok | 10 (ok) |
| bob-ferric-chloride-solution | BRD-P | 160.0 | 116 | ok | 10 (ok) |
| bob-ferric-chloride-solution | BRD-X | 180.0 | 116 | ok | 10 (ok) |
| bob-nitric-acid | BRD-X | 10.0 | 116 | ok | 10 (ok) |
| water | CRB | 227.0 | 172 | ok | 14 (ok) |
| sulfuric-acid | IE | 336.0 | 116 | ok | 10 (ok) |
| bob-nitrogen | NIT | 180.0 | 194 | too long | 16 (ok) |
| sulfuric-acid | PE | 144.0 | 194 | too long | 16 (ok) |
| petroleum-gas | PLA | 2172.0 | 194 | too long | 16 (ok) |
| bob-chlorine | PLA | 1086.0 | 194 | too long | 16 (ok) |
| heavy-oil | WOOD | 889.0 | 172 | ok | 14 (ok) |
