# Floorplan v2 (offline estimate)

Block areas from areas-v3.json (strip area x built/strip factor).

Layout 270.0 x 233 = 62,910.0 tiles, 3 columns, wall in gap 2 at x = 178 (0 = west edge); machine tiles 6,584 (10% of the bounding box). Power plant 67 x 54 extra.
Item belts between blocks: 87; estimated belt tiles between blocks 9,232; from the wall to blocks 4,893.
Cost function: annealed 33,951 vs naive 3-per-column slice order 118,904 (71% lower).

## Blocks

| Block | Machines | Machine tiles | MW | Est. area | w x h | x, y (top left) |
|---|---|---|---|---|---|---|
| NIT (col 1) | 27 | 243 | 8.1 | 546 | 29 x 20 | 4, 6 |
| PE (col 1) | 26 | 104 | 9.4 | 756 | 34 x 23 | 1, 34 |
| WAF (col 1) | 129 | 1161 | 61.9 | 2574 | 36 x 72 | 0, 66 |
| GLS (col 1) | 24 | 196 | 7.4 | 438 | 30 x 15 | 3, 146 |
| PLA (col 1) | 32 | 288 | 15.4 | 800 | 24 x 35 | 6, 168 |
| FIN (col 1) | 8 | 32 | 2.9 | 146 | 10 x 15 | 13, 212 |
| CAB-T (col 2) | 90 | 360 | 32.4 | 2400 | 70 x 35 | 68, 0 |
| IE (col 2) | 84 | 336 | 30.2 | 2376 | 69 x 35 | 68, 43 |
| EC (col 2) | 109 | 436 | 39.2 | 1848 | 61 x 31 | 72, 86 |
| BRD-X (col 2) | 54 | 216 | 19.4 | 1256 | 51 x 26 | 78, 125 |
| BRD-P (col 2) | 100 | 400 | 36.0 | 2236 | 67 x 34 | 70, 159 |
| SOL (col 2) | 71 | 484 | 23.2 | 1984 | 63 x 32 | 72, 201 |
| CRB (col 3) | 23 | 207 | 6.9 | 468 | 27 x 18 | 230, 0 |
| CAB-P (col 3) | 36 | 144 | 13.0 | 1248 | 50 x 25 | 218, 26 |
| BRD-E (col 3) | 72 | 288 | 25.9 | 1130 | 48 x 24 | 220, 59 |
| BEC (col 3) | 91 | 364 | 32.8 | 1152 | 48 x 24 | 220, 91 |
| BRD-A (col 3) | 212 | 848 | 76.3 | 4168 | 53 x 79 | 217, 123 |
| WOOD (col 3) | 53 | 477 | 25.4 | 1008 | 45 x 23 | 221, 210 |

## Belts between blocks

| From | To | Item belts | Centre distance (tiles) | Items /s |
|---|---|---|---|---|
| BEC | BRD-A | 4 | 60 | basic-electronic-components 256 |
| BEC | BRD-E | 6 | 32 | basic-electronic-components 416 |
| BEC | BRD-P | 2 | 214 | basic-electronic-components 128 |
| BEC | BRD-X | 2 | 176 | basic-electronic-components 108 |
| BRD-A | BRD-P | 1 | 154 | advanced-circuit 32 |
| BRD-E | BRD-A | 1 | 92 | electronic-circuit 64 |
| BRD-E | BRD-X | 1 | 208 | electronic-circuit 40 |
| BRD-P | BRD-X | 1 | 38 | processing-unit 6 |
| BRD-P | FIN | 1 | 128 | processing-unit 2 |
| BRD-X | FIN | 1 | 166 | advanced-processing-unit 2 |
| CAB-P | BRD-A | 2 | 124 | copper-cable 128 |
| CAB-P | BRD-E | 5 | 32 | copper-cable 312 |
| CAB-P | PE | 1 | 233 | gilded-copper-cable 72 |
| CAB-T | BEC | 3 | 226 | tinned-copper-cable 182 |
| CAB-T | EC | 5 | 84 | tinned-copper-cable 372 |
| CAB-T | IE | 4 | 43 | tinned-copper-cable 269 |
| CRB | BEC | 2 | 94 | carbon 91 |
| EC | BRD-A | 4 | 202 | electronic-components 256 |
| EC | BRD-P | 4 | 74 | electronic-components 256 |
| EC | BRD-X | 2 | 36 | electronic-components 108 |
| GLS | BRD-P | 1 | 108 | fibreglass-board 32 |
| GLS | BRD-X | 1 | 100 | fibreglass-board 18 |
| IE | BRD-P | 3 | 116 | integrated-electronics 192 |
| IE | BRD-X | 2 | 78 | integrated-electronics 144 |
| NIT | PE | 1 | 30 | silicon-nitride 14 |
| PE | BRD-X | 1 | 177 | processing-electronics 72 |
| PLA | EC | 2 | 170 | plastic-bar 124 |
| PLA | FIN | 1 | 33 | plastic-bar 1 |
| PLA | GLS | 1 | 33 | plastic-bar 25 |
| PLA | IE | 1 | 210 | plastic-bar 67 |
| SOL | BRD-A | 1 | 195 | solder 64 |
| SOL | BRD-E | 2 | 286 | solder 104 |
| SOL | BRD-P | 1 | 41 | solder 64 |
| SOL | BRD-X | 1 | 79 | solder 72 |
| SOL | FIN | 1 | 87 | solder 5 |
| WAF | EC | 4 | 85 | silicon-wafer 248 |
| WAF | IE | 4 | 126 | silicon-wafer 269 |
| WAF | NIT | 1 | 85 | silicon-powder 14 |
| WAF | PE | 2 | 56 | silicon-wafer 86 |
| WOOD | BRD-A | 2 | 59 | resin 32; wood 32 |
| WOOD | BRD-E | 1 | 150 | wood 52 |
| WOOD | SOL | 1 | 145 | resin 62 |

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
| bob-ferric-chloride-solution | BRD-A | 320.0 | 124 | ok | 10 (ok) |
| sulfuric-acid | BRD-P | 40.0 | 133 | ok | 10 (ok) |
| bob-ferric-chloride-solution | BRD-P | 160.0 | 133 | ok | 10 (ok) |
| bob-ferric-chloride-solution | BRD-X | 180.0 | 133 | ok | 10 (ok) |
| bob-nitric-acid | BRD-X | 10.0 | 133 | ok | 10 (ok) |
| water | CRB | 227.0 | 124 | ok | 10 (ok) |
| sulfuric-acid | IE | 336.0 | 133 | ok | 10 (ok) |
| bob-nitrogen | NIT | 180.0 | 218 | too long | 18 (ok) |
| sulfuric-acid | PE | 144.0 | 218 | too long | 18 (ok) |
| petroleum-gas | PLA | 2172.0 | 218 | too long | 18 (ok) |
| bob-chlorine | PLA | 1086.0 | 218 | too long | 18 (ok) |
| heavy-oil | WOOD | 889.0 | 124 | ok | 10 (ok) |
