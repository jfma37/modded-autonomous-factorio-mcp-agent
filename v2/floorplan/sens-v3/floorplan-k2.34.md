# Floorplan v2 (offline estimate)

Block areas from sens-v3/areas-k2.34.json (strip area x built/strip factor).

Layout 299.5 x 274 = 82,063.0 tiles, 3 columns, wall in gap 1 at x = 120 (0 = west edge); machine tiles 6,584 (8% of the bounding box). Power plant 67 x 54 extra.
Item belts between blocks: 87; estimated belt tiles between blocks 10,677; from the wall to blocks 5,241.
Cost function: annealed 41,604 vs naive 3-per-column slice order 116,233 (64% lower).

## Blocks

| Block | Machines | Machine tiles | MW | Est. area | w x h | x, y (top left) |
|---|---|---|---|---|---|---|
| WOOD (col 1) | 53 | 477 | 25.4 | 1008 | 45 x 23 | 18, 1 |
| BRD-A (col 1) | 212 | 848 | 76.3 | 6430 | 81 x 81 | 0, 32 |
| BEC (col 1) | 91 | 364 | 32.8 | 4090 | 79 x 53 | 1, 121 |
| CRB (col 1) | 23 | 207 | 6.9 | 468 | 31 x 16 | 25, 182 |
| BRD-E (col 1) | 72 | 288 | 25.9 | 2270 | 68 x 34 | 6, 206 |
| CAB-P (col 1) | 36 | 144 | 13.0 | 1224 | 50 x 25 | 16, 248 |
| CAB-T (col 2) | 90 | 360 | 32.4 | 2385 | 60 x 40 | 162, 0 |
| EC (col 2) | 109 | 436 | 39.2 | 3931 | 63 x 63 | 160, 48 |
| BRD-P (col 2) | 100 | 400 | 36.0 | 3164 | 57 x 57 | 163, 119 |
| BRD-X (col 2) | 54 | 216 | 19.4 | 1764 | 60 x 30 | 162, 184 |
| SOL (col 2) | 71 | 484 | 23.2 | 1984 | 63 x 32 | 160, 222 |
| FIN (col 2) | 8 | 32 | 2.9 | 271 | 24 x 12 | 180, 262 |
| IE (col 3) | 84 | 336 | 30.2 | 2677 | 43 x 64 | 256, 12 |
| WAF (col 3) | 129 | 1161 | 61.9 | 2574 | 42 x 62 | 257, 84 |
| GLS (col 3) | 24 | 196 | 7.4 | 493 | 32 x 16 | 262, 154 |
| PLA (col 3) | 32 | 288 | 15.4 | 800 | 35 x 24 | 260, 178 |
| PE (col 3) | 26 | 104 | 9.4 | 852 | 42 x 21 | 257, 210 |
| NIT (col 3) | 27 | 243 | 8.1 | 546 | 24 x 24 | 266, 238 |

## Belts between blocks

| From | To | Item belts | Centre distance (tiles) | Items /s |
|---|---|---|---|---|
| BEC | BRD-A | 4 | 75 | basic-electronic-components 256 |
| BEC | BRD-E | 6 | 76 | basic-electronic-components 416 |
| BEC | BRD-P | 2 | 151 | basic-electronic-components 128 |
| BEC | BRD-X | 2 | 202 | basic-electronic-components 108 |
| BRD-A | BRD-P | 1 | 226 | advanced-circuit 32 |
| BRD-E | BRD-A | 1 | 150 | electronic-circuit 64 |
| BRD-E | BRD-X | 1 | 175 | electronic-circuit 40 |
| BRD-P | BRD-X | 1 | 52 | processing-unit 6 |
| BRD-P | FIN | 1 | 120 | processing-unit 2 |
| BRD-X | FIN | 1 | 69 | advanced-processing-unit 2 |
| CAB-P | BRD-A | 2 | 188 | copper-cable 128 |
| CAB-P | BRD-E | 5 | 38 | copper-cable 312 |
| CAB-P | PE | 1 | 278 | gilded-copper-cable 72 |
| CAB-T | BEC | 3 | 278 | tinned-copper-cable 182 |
| CAB-T | EC | 5 | 60 | tinned-copper-cable 372 |
| CAB-T | IE | 4 | 110 | tinned-copper-cable 269 |
| CRB | BEC | 2 | 42 | carbon 91 |
| EC | BRD-A | 4 | 158 | electronic-components 256 |
| EC | BRD-P | 4 | 68 | electronic-components 256 |
| EC | BRD-X | 2 | 120 | electronic-components 108 |
| GLS | BRD-P | 1 | 100 | fibreglass-board 32 |
| GLS | BRD-X | 1 | 124 | fibreglass-board 18 |
| IE | BRD-P | 3 | 190 | integrated-electronics 192 |
| IE | BRD-X | 2 | 242 | integrated-electronics 144 |
| NIT | PE | 1 | 30 | silicon-nitride 14 |
| PE | BRD-X | 1 | 108 | processing-electronics 72 |
| PLA | EC | 2 | 196 | plastic-bar 124 |
| PLA | FIN | 1 | 165 | plastic-bar 1 |
| PLA | GLS | 1 | 28 | plastic-bar 25 |
| PLA | IE | 1 | 146 | plastic-bar 67 |
| SOL | BRD-A | 1 | 316 | solder 64 |
| SOL | BRD-E | 2 | 166 | solder 104 |
| SOL | BRD-P | 1 | 90 | solder 64 |
| SOL | BRD-X | 1 | 39 | solder 72 |
| SOL | FIN | 1 | 30 | solder 5 |
| WAF | EC | 4 | 122 | silicon-wafer 248 |
| WAF | IE | 4 | 71 | silicon-wafer 269 |
| WAF | NIT | 1 | 136 | silicon-powder 14 |
| WAF | PE | 2 | 106 | silicon-wafer 86 |
| WOOD | BRD-A | 2 | 60 | resin 32; wood 32 |
| WOOD | BRD-E | 1 | 210 | wood 52 |
| WOOD | SOL | 1 | 376 | resin 62 |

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
| bob-ferric-chloride-solution | BRD-A | 320.0 | 148 | ok | 12 (ok) |
| sulfuric-acid | BRD-P | 40.0 | 140 | ok | 12 (ok) |
| bob-ferric-chloride-solution | BRD-P | 160.0 | 140 | ok | 12 (ok) |
| bob-ferric-chloride-solution | BRD-X | 180.0 | 140 | ok | 12 (ok) |
| bob-nitric-acid | BRD-X | 10.0 | 140 | ok | 12 (ok) |
| water | CRB | 227.0 | 148 | ok | 12 (ok) |
| sulfuric-acid | IE | 336.0 | 226 | too long | 18 (ok) |
| bob-nitrogen | NIT | 180.0 | 226 | too long | 18 (ok) |
| sulfuric-acid | PE | 144.0 | 226 | too long | 18 (ok) |
| petroleum-gas | PLA | 2172.0 | 226 | too long | 18 (ok) |
| bob-chlorine | PLA | 1086.0 | 226 | too long | 18 (ok) |
| heavy-oil | WOOD | 889.0 | 148 | ok | 12 (ok) |
