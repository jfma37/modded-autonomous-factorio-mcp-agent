# Upstream blueprint books: values

Offline calculation from the two intermediate-product books and all-items.json. Nothing was built or measured.
Full machine speed, no modules or beacons. Target: one module at 0.2/s.

## Needs of one 0.2/s module

"Direct" = what the component blueprints take. "Total" adds what the upstream steps themselves consume.

| Item | Blueprint | Out per copy /s | Direct /s | Total /s | Copies needed |
|---|---|---|---|---|---|
| copper-plate | copper plates-ores (+ copper plates-oxide: 33.1/s) | 172.5 | 159.8 | 159.8 | 0.73 |
| ferric-chloride-solution | ferric chloride solution | 280.0 | 132 | 132.0 | 0.47 |
| sulfuric-acid | sulfuric acid | 175.0 | 104 | 104.0 | 0.59 |
| tin-plate | tin plates | 125.0 | 67.6 | 85.6 | 0.68 |
| Solder plate (bob-solder-alloy) | solder plates | 75.4 | 49.4 | 49.4 | 0.65 |
| plastic-bar | plastic bars | 70.0 | 43.4 | 43.4 | 0.62 |
| iron-plate | iron plates | 35.0 | 20.8 | 21.2 | 0.61 |
| resin | resin | 28.0 | 18.8 | 18.8 | 0.67 |
| carbon | carbon | 56.0 | 18.2 | 40.5 | 0.72 |
| wood | synthetic wood | 28.0 | 16.8 | 16.8 | 0.60 |
| gold-plate | gold plates | 27.5 | 16 | 16.0 | 0.58 |
| silicon-plate | silicon plates | 26.2 | 15.1 | 18.0 | 0.69 |
| aluminium-plate | aluminum plates | 17.5 | 12.8 | 12.8 | 0.73 |
| silver-plate | silver and glass smelting | 10.0 | 6.4 | 6.4 | 0.64 |
| titanium-plate | titanium plates | 8.8 | 6.4 | 6.4 | 0.73 |
| glass | silver and glass smelting | 10.0 | 5 | 5.0 | 0.50 |
| silicon-nitride | silicon nitride | 4.3 | 2.9 | 2.9 | 0.68 |
| nitric-acid | nitric oxide and nitrodegn dioxide and nitric acid | 70.0 | 2 | 2.0 | 0.03 |
| steel-plate | steel plates | 1.2 | 0.2 | 0.2 | 0.16 |

## Every blueprint

"Copies" is what one module needs once all upstream consumption is included.

| Book | Blueprint | Machines | Size (tiles) | Area | Belts | Pipes | Inserters | Poles | Out /s per copy | In /s per copy | Copies, 1 module | Validator errors |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| chemicals | carbon dioxide and limestone | 24 x chemical-plant-4 | 27x38 | 1026 | 163 | 149 | 48 | 0 | limestone 42.0, carbon-dioxide 1050.0 | stone 42.0 | 0.67 | 0 |
| chemicals | salt | 12 x electric-chemical-mixing-furnace-2 | 11x19 | 209 | 17 | 38 | 12 | 0 | salt 96.0 | water 2400.0 | 0.44 | 0 |
| chemicals | carbon | 14 x electric-chemical-mixing-furnace-2 | 17x24 | 408 | 58 | 80 | 28 | 0 | carbon 56.0 | water 140.0, coal 28.0 | 0.72 | 0 |
| chemicals | sodium bicarbonate and ammonium chloride | 8 x chemical-plant-4 | 16x26 | 416 | 70 | 67 | 16 | 0 | sodium-bicarbonate 28.0, ammonium-chloride 28.0 | ammoniated-brine 280.0, carbon-dioxide 700.0 | 0.63 | 0 |
| chemicals | sodium carbonate and carbon dioxide and pure water | 4 x chemical-plant-4 | 17x26 | 442 | 28 | 59 | 8 | 0 | sodium-carbonate 14.0, carbon-dioxide 350.0, pure-water 140.0 | sodium-bicarbonate 28.0 | 0.63 | 0 |
| chemicals | sodium cobaltate and carbon dioxide and oxygen | 6 x chemical-plant-4 | 19x26 | 494 | 63 | 65 | 18 | 0 | sodium-cobaltate 8.8, oxygen 350.0, carbon-dioxide 262.5 | sodium-carbonate 10.5, cobalt-oxide 8.8 | 0.84 | 0 |
| chemicals | gold plates | 22 x electric-chemical-mixing-furnace-2 | 17x35 | 595 | 94 | 118 | 44 | 0 | gold-plate 27.5 | gold-ore 27.5, chlorine 82.5 | 0.58 | 0 |
| chemicals | salt water electrolysis | 22 x electrolyser-5 | 19x60 | 1140 | 139 | 368 | 44 | 0 | sodium-hydroxide 38.5, chlorine 962.5, hydrogen 385.0 | salt 38.5, pure-water 385.0 | 0.63 | 0 |
| chemicals | water eletrolysis | 32 x electrolyser-5 | 23x50 | 1150 | 0 | 359 | 0 | 0 | hydrogen 1120.0, oxygen 700.0 | pure-water 560.0 | 0.31 | 0 |
| chemicals | pure water | 8 x chemical-plant-4 | 9x26 | 234 | 0 | 63 | 0 | 0 | pure-water 1400.0 | water 1400.0 | 0.36 | 0 |
| chemicals | ferric chloride solution | 4 x chemical-plant-4 | 15x19 | 285 | 8 | 61 | 4 | 0 | ferric-chloride-solution 280.0 | iron-ore 5.6, hydrogen-chloride 168.0 | 0.47 | 0 |
| chemicals | nitrogen | 2 x air-pump-4, 6 x chemical-plant-4 | 12x30 | 360 | 0 | 96 | 0 | 0 | liquid-air 1000.0, nitrogen 420.0, oxygen 105.0 | liquid-air 525.0 | 0.61 | 0 |
| chemicals | brine | 4 x chemical-plant-4 | 15x20 | 300 | 10 | 57 | 4 | 0 | brine 280.0 | salt 28.0, pure-water 280.0 | 0.63 | 0 |
| chemicals | ammoniated brine | 8 x chemical-plant-4 | 11x30 | 330 | 0 | 92 | 0 | 0 | ammoniated-brine 280.0 | brine 280.0, ammonia 700.0 | 0.63 | 0 |
| chemicals | plastic bars | 10 x chemical-plant-4 | 13x24 | 312 | 18 | 79 | 10 | 0 | plastic-bar 70.0 | petroleum-gas 700.0, chlorine 350.0 | 0.62 | 0 |
| chemicals | synthetic wood | 4 x chemical-plant-4 | 11x8 | 88 | 6 | 18 | 4 | 0 | wood 28.0 | heavy-oil 140.0 | 0.60 | 0 |
| chemicals | resin | 8 x chemical-plant-4 | 11x16 | 176 | 14 | 34 | 8 | 0 | resin 28.0 | heavy-oil 280.0 | 0.67 | 0 |
| chemicals | petroluem gas sweetening | 10 x chemical-plant-4 | 12x30 | 360 | 0 | 119 | 0 | 0 | petroleum-gas 700.0, hydrogen-sulfide 525.0 | sour-gas 700.0 | 0.62 | 0 |
| chemicals | basic oil processing | 12 x oil-refinery-4 | 13x45 | 585 | 0 | 114 | 0 | 0 | sour-gas 588.0 | crude-oil 840.0 | 0.55 | 0 |
| chemicals | carbon dioxide mediated oil processing | 10 x oil-refinery-4 | 27x55 | 1485 | 0 | 268 | 0 | 0 | heavy-oil 420.0, light-oil 280.0, sour-gas 175.0 | carbon-dioxide 350.0, crude-oil 700.0 | 0.65 | 0 |
| chemicals | sulfuric acid | 1 x chemical-plant-4 | 16x9 | 144 | 0 | 18 | 0 | 0 | sulfuric-acid 175.0 | hydrogen-sulfide 175.0, oxygen 350.0 | 0.59 | 0 |
| chemicals | silicon nitride | 8 x electric-chemical-mixing-furnace-2 | 17x15 | 255 | 31 | 52 | 16 | 0 | silicon-nitride 4.3 | silicon-powder 4.3, nitrogen 53.3 | 0.68 | 0 |
| chemicals | ammonia | 10 x chemical-plant-4 | 11x34 | 374 | 0 | 109 | 0 | 0 | ammonia 700.0 | nitrogen 350.0, hydrogen 840.0 | 0.63 | 0 |
| chemicals | calcium chloride and hydrogen | 10 x chemical-plant-4 | 13x35 | 455 | 63 | 77 | 20 | 0 | calcium-chloride 35.0, hydrogen 350.0 | hydrogen-chloride 875.0, limestone 35.0 | 0.70 | 0 |
| chemicals | nitric oxide and nitrodegn dioxide and nitric acid | 1 x chemical-plant-4, 1 x chemical-plant-4, 1 x chemical-plant-4 | 10x29 | 290 | 0 | 28 | 0 | 0 | nitric-oxide 70.0, pure-water 42.0, nitrogen-dioxide 70.0, nitric-acid 70.0 | ammonia 70.0, oxygen 122.5, nitric-oxide 70.0, nitrogen-dioxide 70.0, hydrogen-peroxide 70.0 | 0.03 | 0 |
| chemicals | hydrogen chloride | 12 x chemical-plant-4 | 11x40 | 440 | 0 | 128 | 0 | 0 | hydrogen-chloride 1050.0 | chlorine 525.0, hydrogen 420.0 | 0.66 | 0 |
| chemicals | hydrogen peroxide | 4 x chemical-plant-4 | 13x22 | 286 | 0 | 61 | 0 | 0 | hydrogen-peroxide 112.0 | hydrogen 224.0, oxygen 280.0 | 0.02 | 0 |
| chemicals | steel plates | 1 x electric-chemical-mixing-furnace-2 | 7x7 | 49 | 9 | 2 | 2 | 0 | steel-plate 1.2 | iron-plate 2.5, oxygen 12.5 | 0.16 | 0 |
| smelting | silver and glass smelting | 8 x electric-chemical-mixing-furnace-2, 8 x electric-chemical-mixing-furnace-2 | 13x25 | 325 | 67 | 0 | 32 | 0 | silver-plate 10.0, glass 10.0 | silver-ore 10.0, quartz 10.0 | 0.64 | 0 |
| smelting | iron plates | 28 x electric-chemical-mixing-furnace-2 | 13x43 | 559 | 121 | 0 | 56 | 0 | iron-plate 35.0 | iron-ore 35.0 | 0.61 | 0 |
| smelting | lead plates | 40 x electric-chemical-mixing-furnace-2 | 13x61 | 793 | 175 | 0 | 80 | 0 | lead-plate 50.0 | lead-ore 50.0 | 0.63 | 0 |
| smelting | tin plates | 100 x electric-chemical-mixing-furnace-2 | 28x76 | 2128 | 440 | 0 | 200 | 0 | tin-plate 125.0 | tin-ore 125.0 | 0.68 | 0 |
| smelting | copper plates-ores | 138 x electric-chemical-mixing-furnace-2 | 41x70 | 2870 | 603 | 0 | 276 | 0 | copper-plate 172.5 | copper-ore 172.5 | 0.73 | 0 |
| smelting | copper plates-oxide | 23 x electric-chemical-mixing-furnace-2 | 24x56 | 1344 | 466 | 131 | 115 | 0 | copper-plate 33.1, cobalt-oxide 7.4 | copper-ore 25.8, carbon 3.7, hydrogen 18.4, limestone 3.7 | 1.00 | 0 |
| smelting | alumina | 10 x electric-chemical-mixing-furnace-2 | 15x17 | 255 | 66 | 0 | 30 | 0 | alumina 20.0 | sodium-hydroxide 20.0, bauxite-ore 20.0 | 0.64 | 0 |
| smelting | aluminum plates | 8 x electrolyser-5 | 15x14 | 210 | 53 | 0 | 24 | 0 | aluminium-plate 17.5 | alumina 17.5, carbon 8.8 | 0.73 | 0 |
| smelting | silicon plates | 12 x electrolyser-5 | 17x20 | 340 | 125 | 0 | 48 | 0 | silicon-plate 26.2 | calcium-chloride 26.2, carbon 13.1, quartz 26.2 | 0.69 | 0 |
| smelting | titanium plates | 4 x electrolyser-5 | 17x8 | 136 | 35 | 0 | 16 | 0 | titanium-plate 8.8 | calcium-chloride 8.8, carbon 4.4, rutile-ore 8.8 | 0.73 | 0 |
| smelting | powedered silicon | 8 x assembling-machine-6 | 13x14 | 182 | 33 | 0 | 16 | 0 | silicon-powder 5.6 | silicon-plate 5.6 | 0.52 | 0 |
| smelting | solder plates | 12 x electric-chemical-mixing-furnace-2 | 15x20 | 300 | 83 | 0 | 36 | 0 | Solder plate (bob-solder-alloy) 75.4 | tin-plate 27.4, lead-plate 48.0 | 0.65 | 0 |

## Entity counts by prototype

- **carbon dioxide and limestone** (392): bob-ultimate-transport-belt 163, pipe-to-ground 62, pipe 60, fast-inserter 48, bob-storage-tank-all-corners-4 27, bob-chemical-plant-4 24, creative-mod_inf-provider-chest 4, mdrn-ultimate-loader 4
- **salt** (79): pipe 36, bob-ultimate-transport-belt 17, bob-electric-chemical-mixing-furnace-2 12, fast-inserter 12, pipe-to-ground 2
- **carbon** (184): bob-ultimate-transport-belt 58, pipe 50, pipe-to-ground 30, fast-inserter 28, bob-electric-chemical-mixing-furnace-2 14, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **sodium bicarbonate and ammonium chloride** (161): bob-ultimate-transport-belt 63, pipe-to-ground 37, pipe 30, bob-chemical-plant-4 8, fast-inserter 8, long-fast-inserter 8, bob-ultimate-splitter 4, bob-ultimate-underground-belt 3
- **sodium carbonate and carbon dioxide and pure water** (103): bob-ultimate-transport-belt 28, pipe 23, bob-storage-tank-all-corners-4 20, pipe-to-ground 16, fast-inserter 4, bob-chemical-plant-4 4, long-fast-inserter 4, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **sodium cobaltate and carbon dioxide and oxygen** (160): bob-ultimate-transport-belt 63, pipe 31, pipe-to-ground 24, long-fast-inserter 12, bob-storage-tank-all-corners-4 10, fast-inserter 6, bob-chemical-plant-4 6, creative-mod_inf-provider-chest 4, mdrn-ultimate-loader 4
- **gold plates** (282): bob-ultimate-transport-belt 94, pipe 72, pipe-to-ground 46, fast-inserter 44, bob-electric-chemical-mixing-furnace-2 22, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **salt water electrolysis** (577): pipe-to-ground 182, pipe 166, bob-ultimate-transport-belt 139, fast-inserter 44, bob-electrolyser-5 22, bob-storage-tank-all-corners-4 20, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **water eletrolysis** (391): pipe 199, pipe-to-ground 132, bob-electrolyser-5 32, bob-storage-tank-all-corners-4 28
- **pure water** (71): pipe 52, bob-storage-tank-all-corners-4 9, bob-chemical-plant-4 8, pipe-to-ground 2
- **ferric chloride solution** (81): pipe 28, pipe-to-ground 18, bob-storage-tank-all-corners-4 15, bob-ultimate-transport-belt 8, fast-inserter 4, bob-chemical-plant-4 4, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **nitrogen** (104): pipe 60, pipe-to-ground 24, bob-storage-tank-all-corners-4 12, bob-chemical-plant-4 6, bob-air-pump-4 2
- **brine** (79): pipe 30, pipe-to-ground 18, bob-ultimate-transport-belt 10, bob-storage-tank-all-corners-4 9, fast-inserter 4, bob-chemical-plant-4 4, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **ammoniated brine** (100): pipe 47, pipe-to-ground 36, bob-storage-tank-all-corners-4 9, bob-chemical-plant-4 8
- **plastic bars** (117): pipe-to-ground 43, pipe 36, bob-ultimate-transport-belt 18, bob-chemical-plant-4 10, fast-inserter 10
- **synthetic wood** (32): pipe 16, bob-ultimate-transport-belt 6, bob-chemical-plant-4 4, fast-inserter 4, pipe-to-ground 2
- **resin** (64): pipe 32, bob-ultimate-transport-belt 14, bob-chemical-plant-4 8, fast-inserter 8, pipe-to-ground 2
- **petroluem gas sweetening** (129): pipe 72, pipe-to-ground 39, bob-chemical-plant-4 10, bob-storage-tank-all-corners-4 8
- **basic oil processing** (126): pipe 96, bob-storage-tank-all-corners-4 16, bob-oil-refinery-4 12, pipe-to-ground 2
- **carbon dioxide mediated oil processing** (314): pipe 124, pipe-to-ground 108, flare-stack 36, bob-storage-tank-all-corners-4 36, bob-oil-refinery-4 10
- **sulfuric acid** (19): pipe 9, bob-storage-tank-all-corners-4 9, bob-chemical-plant-4 1
- **silicon nitride** (111): pipe 38, bob-ultimate-transport-belt 31, fast-inserter 16, pipe-to-ground 14, bob-electric-chemical-mixing-furnace-2 8, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **ammonia** (119): pipe 58, pipe-to-ground 42, bob-chemical-plant-4 10, bob-storage-tank-all-corners-4 9
- **calcium chloride and hydrogen** (174): bob-ultimate-transport-belt 63, pipe-to-ground 40, pipe 28, fast-inserter 20, bob-chemical-plant-4 10, bob-storage-tank-all-corners-4 9, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **nitric oxide and nitrodegn dioxide and nitric acid** (31): pipe 19, bob-storage-tank-all-corners-4 9, bob-chemical-plant-4 3
- **hydrogen chloride** (140): pipe 67, pipe-to-ground 52, bob-chemical-plant-4 12, bob-storage-tank-all-corners-4 9
- **hydrogen peroxide** (65): pipe 34, pipe-to-ground 18, bob-storage-tank-all-corners-4 9, bob-chemical-plant-4 4
- **steel plates** (16): bob-ultimate-transport-belt 9, fast-inserter 2, pipe 2, bob-electric-chemical-mixing-furnace-2 1, creative-mod_inf-provider-chest 1, mdrn-ultimate-loader 1
- **silver and glass smelting** (119): bob-ultimate-transport-belt 67, fast-inserter 32, bob-electric-chemical-mixing-furnace-2 16, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **iron plates** (209): bob-ultimate-transport-belt 121, fast-inserter 56, bob-electric-chemical-mixing-furnace-2 28, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **lead plates** (299): bob-ultimate-transport-belt 175, fast-inserter 80, bob-electric-chemical-mixing-furnace-2 40, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **tin plates** (748): bob-ultimate-transport-belt 440, fast-inserter 200, bob-electric-chemical-mixing-furnace-2 100, creative-mod_inf-provider-chest 4, mdrn-ultimate-loader 4
- **copper plates-ores** (1029): bob-ultimate-transport-belt 603, fast-inserter 276, bob-electric-chemical-mixing-furnace-2 138, creative-mod_inf-provider-chest 6, mdrn-ultimate-loader 6
- **copper plates-oxide** (747): bob-ultimate-transport-belt 459, pipe 94, long-fast-inserter 69, fast-inserter 46, pipe-to-ground 36, bob-electric-chemical-mixing-furnace-2 23, creative-mod_inf-provider-chest 6, mdrn-ultimate-loader 6, bob-ultimate-splitter 4, bob-ultimate-underground-belt 3, ee-infinity-pipe 1
- **alumina** (114): bob-ultimate-transport-belt 66, fast-inserter 20, long-fast-inserter 10, bob-electric-chemical-mixing-furnace-2 10, creative-mod_inf-provider-chest 4, mdrn-ultimate-loader 4
- **aluminum plates** (93): bob-ultimate-transport-belt 53, fast-inserter 16, long-fast-inserter 8, bob-electrolyser-5 8, creative-mod_inf-provider-chest 4, mdrn-ultimate-loader 4
- **silicon plates** (197): bob-ultimate-transport-belt 125, fast-inserter 24, long-fast-inserter 24, bob-electrolyser-5 12, creative-mod_inf-provider-chest 6, mdrn-ultimate-loader 6
- **titanium plates** (67): bob-ultimate-transport-belt 35, fast-inserter 8, long-fast-inserter 8, creative-mod_inf-provider-chest 6, mdrn-ultimate-loader 6, bob-electrolyser-5 4
- **powedered silicon** (61): bob-ultimate-transport-belt 33, fast-inserter 16, bob-assembling-machine-6 8, creative-mod_inf-provider-chest 2, mdrn-ultimate-loader 2
- **solder plates** (139): bob-ultimate-transport-belt 83, fast-inserter 24, long-fast-inserter 12, bob-electric-chemical-mixing-furnace-2 12, creative-mod_inf-provider-chest 4, mdrn-ultimate-loader 4

## Raw inputs from outside, per 0.2/s module

| Raw input | /s |
|---|---|
| water | 1654.6 |
| crude-oil | 911.4 |
| copper-ore | 152.4 |
| tin-ore | 85.6 |
| lead-ore | 31.4 |
| stone | 28.1 |
| quartz | 24.4 |
| iron-ore | 23.8 |
| coal | 20.2 |
| gold-ore | 16.0 |
| bauxite-ore | 12.8 |
| silver-ore | 6.4 |
| rutile-ore | 6.4 |

## Notes

- Flare stacks (36, carbon dioxide mediated oil processing) are voiding entities and are not counted as machines.
- Machines without a recipe: none. Blueprints carrying modules: none.
- Sum of validator errors: 0.
- Solder (bob-solder) is made by "tesi bobs solder" in the components book: 9 machines, 90/s per copy against 61.8/s needed. Solder plate comes from "solder plates" (smelting book), tin + lead recipe. Every recipe needed is now covered.
- Copies assume one copy of the copper-plates-oxide blueprint per module, with its cobalt oxide fed to the cobaltate blueprint.
