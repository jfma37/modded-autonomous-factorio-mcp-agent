# Floorplan v2 (offline estimate)

Block areas from areas-v3.json (strip area x built/strip factor).

Layout 294.5 x 225 = 66,262.5 tiles, 3 columns, wall in gap 1 at x = 114 (0 = west edge); machine tiles 6,584 (10% of the bounding box). Power plant 67 x 54 extra.
Item belts between blocks: 87; estimated belt tiles between blocks 9,288; from the wall to blocks 4,741.
Cost function: annealed 34,892 vs naive 3-per-column slice order 115,931 (70% lower).

## Blocks

| Block | Machines | Machine tiles | MW | Est. area | w x h | x, y (top left) |
|---|---|---|---|---|---|---|
| CRB (col 1) | 23 | 207 | 6.9 | 665 | 32 x 22 | 21, 0 |
| BEC (col 1) | 91 | 364 | 32.8 | 2307 | 68 x 34 | 3, 30 |
| BRD-A (col 1) | 212 | 848 | 76.3 | 3627 | 74 x 50 | 0, 72 |
| CAB-P (col 1) | 36 | 144 | 13.0 | 1224 | 50 x 25 | 12, 130 |
| BRD-E (col 1) | 72 | 288 | 25.9 | 1280 | 51 x 26 | 12, 163 |
| WOOD (col 1) | 53 | 477 | 25.4 | 1548 | 56 x 28 | 9, 197 |
| CAB-T (col 2) | 90 | 360 | 32.4 | 2385 | 60 x 40 | 153, 4 |
| BRD-P (col 2) | 100 | 400 | 36.0 | 1785 | 60 x 30 | 153, 52 |
| EC (col 2) | 109 | 436 | 39.2 | 2218 | 58 x 39 | 154, 90 |
| FIN (col 2) | 8 | 32 | 2.9 | 153 | 18 x 9 | 174, 136 |
| BRD-X (col 2) | 54 | 216 | 19.4 | 995 | 45 x 23 | 160, 154 |
| SOL (col 2) | 71 | 484 | 23.2 | 1984 | 55 x 37 | 156, 184 |
| GLS (col 3) | 24 | 196 | 7.4 | 573 | 34 x 17 | 254, 5 |
| PLA (col 3) | 32 | 288 | 15.4 | 1014 | 39 x 26 | 251, 30 |
| IE (col 3) | 84 | 336 | 30.2 | 1510 | 48 x 32 | 246, 64 |
| WAF (col 3) | 129 | 1161 | 61.9 | 2574 | 42 x 62 | 250, 104 |
| PE (col 3) | 26 | 104 | 9.4 | 480 | 27 x 18 | 257, 174 |
| NIT (col 3) | 27 | 243 | 8.1 | 776 | 40 x 20 | 250, 200 |

## Belts between blocks

| From | To | Item belts | Centre distance (tiles) | Items /s |
|---|---|---|---|---|
| BEC | BRD-A | 4 | 50 | basic-electronic-components 256 |
| BEC | BRD-E | 6 | 129 | basic-electronic-components 416 |
| BEC | BRD-P | 2 | 166 | basic-electronic-components 128 |
| BEC | BRD-X | 2 | 264 | basic-electronic-components 108 |
| BRD-A | BRD-P | 1 | 176 | advanced-circuit 32 |
| BRD-E | BRD-A | 1 | 79 | electronic-circuit 64 |
| BRD-E | BRD-X | 1 | 157 | electronic-circuit 40 |
| BRD-P | BRD-X | 1 | 98 | processing-unit 6 |
| BRD-P | FIN | 1 | 74 | processing-unit 2 |
| BRD-X | FIN | 1 | 24 | advanced-processing-unit 2 |
| CAB-P | BRD-A | 2 | 46 | copper-cable 128 |
| CAB-P | BRD-E | 5 | 34 | copper-cable 312 |
| CAB-P | PE | 1 | 274 | gilded-copper-cable 72 |
| CAB-T | BEC | 3 | 170 | tinned-copper-cable 182 |
| CAB-T | EC | 5 | 86 | tinned-copper-cable 372 |
| CAB-T | IE | 4 | 144 | tinned-copper-cable 269 |
| CRB | BEC | 2 | 36 | carbon 91 |
| EC | BRD-A | 4 | 158 | electronic-components 256 |
| EC | BRD-P | 4 | 42 | electronic-components 256 |
| EC | BRD-X | 2 | 56 | electronic-components 108 |
| GLS | BRD-P | 1 | 140 | fibreglass-board 32 |
| GLS | BRD-X | 1 | 239 | fibreglass-board 18 |
| IE | BRD-P | 3 | 101 | integrated-electronics 192 |
| IE | BRD-X | 2 | 172 | integrated-electronics 144 |
| NIT | PE | 1 | 27 | silicon-nitride 14 |
| PE | BRD-X | 1 | 106 | processing-electronics 72 |
| PLA | EC | 2 | 154 | plastic-bar 124 |
| PLA | FIN | 1 | 186 | plastic-bar 1 |
| PLA | GLS | 1 | 30 | plastic-bar 25 |
| PLA | IE | 1 | 37 | plastic-bar 67 |
| SOL | BRD-A | 1 | 252 | solder 64 |
| SOL | BRD-E | 2 | 173 | solder 104 |
| SOL | BRD-P | 1 | 136 | solder 64 |
| SOL | BRD-X | 1 | 38 | solder 72 |
| SOL | FIN | 1 | 62 | solder 5 |
| WAF | EC | 4 | 114 | silicon-wafer 248 |
| WAF | IE | 4 | 55 | silicon-wafer 269 |
| WAF | NIT | 1 | 75 | silicon-powder 14 |
| WAF | PE | 2 | 48 | silicon-wafer 86 |
| WOOD | BRD-A | 2 | 114 | resin 32; wood 32 |
| WOOD | BRD-E | 1 | 35 | wood 52 |
| WOOD | SOL | 1 | 154 | resin 62 |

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
| bob-ferric-chloride-solution | BRD-A | 320.0 | 133 | ok | 10 (ok) |
| sulfuric-acid | BRD-P | 40.0 | 126 | ok | 10 (ok) |
| bob-ferric-chloride-solution | BRD-P | 160.0 | 126 | ok | 10 (ok) |
| bob-ferric-chloride-solution | BRD-X | 180.0 | 126 | ok | 10 (ok) |
| bob-nitric-acid | BRD-X | 10.0 | 126 | ok | 10 (ok) |
| water | CRB | 227.0 | 133 | ok | 10 (ok) |
| sulfuric-acid | IE | 336.0 | 213 | too long | 16 (ok) |
| bob-nitrogen | NIT | 180.0 | 213 | too long | 16 (ok) |
| sulfuric-acid | PE | 144.0 | 213 | too long | 16 (ok) |
| petroleum-gas | PLA | 2172.0 | 213 | too long | 16 (ok) |
| bob-chlorine | PLA | 1086.0 | 213 | too long | 16 (ok) |
| heavy-oil | WOOD | 889.0 | 133 | ok | 10 (ok) |
