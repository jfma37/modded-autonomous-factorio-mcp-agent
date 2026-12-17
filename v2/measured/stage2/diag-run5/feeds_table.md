# Feed points of the factory, run 5 copy, steady rows 12-60 (49 one-minute windows, brains 0.970 /s)

need = design rate of the net / 1.05 (the factory was built for 1.05 /s, so this is the need at 1.0 /s). Fluid need is the LP wall total split evenly over the feeds of that fluid. Belt `delivered` = items per second passing the port tile (unique-id counter, every tick). `dens` = items per belt tile (both lanes) on the 3 belt tiles before the port, full = 8; a belt that is backed up shows 7-8, a freely flowing one 3-6, a thin one < 3.

## Belt feeds (67), sorted by delivered / need

| net | item | port tile | need /s | delivered /s | ratio | lane 1 / lane 2 | dens | state |
|---|---|---|---|---|---|---|---|---|
| 498 | bob-tin-plate | 117.5, 519.5 | 30.46 | 21.67 | 0.712 | 7.3 / 14.4 | 4.0 | flowing |
| 519 | copper-plate | 117.5, 530.5 | 45.50 | 32.51 | 0.715 | 15.9 / 16.6 | 5.2 | flowing |
| 499 | bob-tin-plate | 117.5, 527.5 | 30.46 | 23.38 | 0.768 | 9.0 / 14.4 | 4.9 | flowing |
| 520 | copper-plate | 117.5, 523.5 | 45.50 | 35.07 | 0.771 | 17.9 / 17.2 | 5.1 | flowing |
| 478 | bob-aluminium-plate | 117.5, 847.5 | 16.31 | 13.10 | 0.803 | 4.2 / 8.9 | 4.9 | flowing |
| 531 | copper-plate | 429.5, 459.5 | 60.66 | 50.15 | 0.827 | 25.0 / 25.1 | 8.0 | backed up |
| 486 | bob-silicon-plate | 127.5, 459.5 | 13.23 | 11.05 | 0.835 | 5.5 / 5.5 | 7.2 | backed up |
| 517 | coal | 374.5, 459.5 | 11.35 | 9.53 | 0.840 | 9.5 / 0.0 | 7.7 | backed up |
| 487 | bob-silicon-plate | 140.5, 459.5 | 13.23 | 11.43 | 0.864 | 5.7 / 5.7 | 7.3 | backed up |
| 542 | iron-plate | 117.5, 853.5 | 59.43 | 53.25 | 0.896 | 33.3 / 19.9 | 5.2 | flowing |
| 528 | copper-plate | 395.5, 459.5 | 37.90 | 34.89 | 0.921 | 0.9 / 34.0 | 8.0 | backed up |
| 494 | bob-silver-plate | 229.5, 459.5 | 5.35 | 4.97 | 0.929 | 5.0 / 0.0 | 6.5 | flowing |
| 535 | copper-plate | 230.5, 459.5 | 5.35 | 4.97 | 0.929 | 0.0 / 5.0 | 7.3 | backed up |
| 508 | bob-tin-plate | 226.5, 459.5 | 48.15 | 44.75 | 0.929 | 21.1 / 23.6 | 6.1 | flowing |
| 513 | bob-titanium-plate | 180.5, 903.5 | 16.76 | 16.01 | 0.955 | 15.5 / 0.5 | 6.3 | flowing |
| 532 | copper-plate | 455.5, 480.5 | 30.32 | 29.20 | 0.963 | 0.2 / 29.0 | 6.7 | flowing |
| 479 | bob-aluminium-plate | 117.5, 846.5 | 16.31 | 15.72 | 0.963 | 15.5 / 0.2 | 7.6 | backed up |
| 518 | coal | 384.5, 459.5 | 11.35 | 10.95 | 0.965 | 0.0 / 10.9 | - | underground port |
| 500 | bob-tin-plate | 117.5, 529.5 | 30.46 | 29.45 | 0.967 | 15.0 / 14.4 | 5.5 | flowing |
| 541 | copper-plate | 117.5, 674.5 | 36.00 | 34.88 | 0.969 | 15.3 / 19.6 | 7.6 | backed up |
| 483 | bob-gold-plate | 117.5, 685.5 | 36.00 | 34.89 | 0.969 | 20.5 / 14.4 | 4.2 | flowing |
| 482 | bob-gold-plate | 396.5, 459.5 | 24.00 | 23.26 | 0.969 | 8.3 / 15.0 | 4.6 | flowing |
| 485 | bob-quartz | 323.5, 459.5 | 25.00 | 24.27 | 0.971 | 11.7 / 12.6 | 6.8 | flowing |
| 521 | copper-plate | 117.5, 522.5 | 45.50 | 44.18 | 0.971 | 27.0 / 17.2 | 5.0 | flowing |
| 511 | bob-tin-plate | 117.5, 672.5 | 32.00 | 31.09 | 0.972 | 16.2 / 14.9 | 7.6 | backed up |
| 538 | copper-plate | 117.5, 682.5 | 32.00 | 31.09 | 0.972 | 15.7 / 15.4 | 6.7 | flowing |
| 484 | bob-gold-plate | 212.5, 903.5 | 20.00 | 19.43 | 0.972 | 5.1 / 14.4 | 5.2 | flowing |
| 540 | copper-plate | 117.5, 690.5 | 32.00 | 31.09 | 0.972 | 14.4 / 16.7 | 5.5 | flowing |
| 497 | bob-silver-plate | 117.5, 680.5 | 32.00 | 31.09 | 0.972 | 19.2 / 11.9 | 4.6 | flowing |
| 537 | copper-plate | 257.5, 459.5 | 6.42 | 6.25 | 0.973 | 6.2 / 0.0 | 6.3 | flowing |
| 510 | bob-tin-plate | 258.5, 459.5 | 57.78 | 56.22 | 0.973 | 25.6 / 30.6 | 7.3 | backed up |
| 496 | bob-silver-plate | 262.5, 459.5 | 6.42 | 6.25 | 0.973 | 0.0 / 6.2 | 6.9 | flowing |
| 512 | bob-tin-plate | 117.5, 678.5 | 32.00 | 31.42 | 0.982 | 15.2 / 16.2 | 8.0 | backed up |
| 539 | copper-plate | 117.5, 669.5 | 32.00 | 31.42 | 0.982 | 14.6 / 16.8 | 6.7 | flowing |
| 514 | bob-titanium-plate | 195.5, 903.5 | 15.24 | 15.07 | 0.989 | 0.6 / 14.5 | 6.7 | flowing |
| 488 | bob-silicon-plate | 153.5, 459.5 | 13.23 | 13.08 | 0.989 | 6.6 / 6.5 | 7.2 | backed up |
| 493 | bob-silver-plate | 214.5, 459.5 | 5.35 | 5.30 | 0.990 | 0.0 / 5.3 | 7.0 | flowing |
| 534 | copper-plate | 212.5, 459.5 | 5.35 | 5.30 | 0.990 | 5.3 / 0.0 | 6.7 | flowing |
| 507 | bob-tin-plate | 210.5, 459.5 | 48.15 | 47.71 | 0.991 | 24.8 / 22.9 | 7.2 | backed up |
| 495 | bob-silver-plate | 246.5, 459.5 | 5.35 | 5.35 | 0.999 | 0.0 / 5.3 | 7.3 | backed up |
| 536 | copper-plate | 241.5, 459.5 | 5.35 | 5.35 | 0.999 | 5.3 / 0.0 | 6.7 | flowing |
| 509 | bob-tin-plate | 242.5, 459.5 | 48.15 | 48.12 | 0.999 | 22.7 / 25.4 | 6.2 | flowing |
| 492 | bob-silicon-plate | 205.5, 459.5 | 14.40 | 14.44 | 1.003 | 6.7 / 7.7 | 7.3 | backed up |
| 530 | copper-plate | 418.5, 459.5 | 60.66 | 62.09 | 1.024 | 30.9 / 31.2 | 7.0 | flowing |
| 516 | coal | 371.5, 459.5 | 11.35 | 11.80 | 1.039 | 0.0 / 11.8 | 7.7 | backed up |
| 515 | coal | 361.5, 459.5 | 11.35 | 11.80 | 1.040 | 11.8 / 0.0 | 7.3 | backed up |
| 544 | steel-plate | 117.5, 676.5 | 1.00 | 1.04 | 1.041 | 0.0 / 1.0 | 1.3 | thin |
| 503 | bob-tin-plate | 117.5, 528.5 | 30.46 | 31.99 | 1.050 | 15.9 / 16.1 | 5.1 | flowing |
| 505 | bob-tin-plate | 191.5, 459.5 | 30.46 | 32.00 | 1.051 | 9.3 / 22.7 | 5.3 | flowing |
| 506 | bob-tin-plate | 200.5, 459.5 | 30.46 | 32.00 | 1.051 | 9.3 / 22.7 | 5.4 | flowing |
| 504 | bob-tin-plate | 117.5, 524.5 | 30.46 | 32.00 | 1.051 | 15.9 / 16.1 | 5.0 | flowing |
| 501 | bob-tin-plate | 117.5, 526.5 | 30.46 | 32.00 | 1.051 | 17.3 / 14.7 | 4.1 | flowing |
| 502 | bob-tin-plate | 117.5, 525.5 | 30.46 | 32.00 | 1.051 | 17.3 / 14.7 | 4.0 | flowing |
| 491 | bob-silicon-plate | 192.5, 459.5 | 11.90 | 12.52 | 1.052 | 6.3 / 6.2 | 7.2 | backed up |
| 525 | copper-plate | 180.5, 459.5 | 45.50 | 48.00 | 1.055 | 25.2 / 22.8 | 5.3 | flowing |
| 524 | copper-plate | 117.5, 520.5 | 45.50 | 48.00 | 1.055 | 25.2 / 22.8 | 4.8 | flowing |
| 523 | copper-plate | 117.5, 521.5 | 45.50 | 48.00 | 1.055 | 28.9 / 19.1 | 4.6 | flowing |
| 522 | copper-plate | 117.5, 532.5 | 45.50 | 48.00 | 1.055 | 28.9 / 19.1 | 5.4 | flowing |
| 527 | copper-plate | 197.5, 459.5 | 45.50 | 48.00 | 1.055 | 19.0 / 29.0 | 6.0 | flowing |
| 526 | copper-plate | 187.5, 459.5 | 45.50 | 48.00 | 1.055 | 19.0 / 29.0 | 5.5 | flowing |
| 529 | copper-plate | 407.5, 459.5 | 60.66 | 64.00 | 1.055 | 32.0 / 32.0 | 6.6 | flowing |
| 533 | copper-plate | 455.5, 479.5 | 7.58 | 8.00 | 1.055 | 0.0 / 8.0 | 7.6 | backed up |
| 489 | bob-silicon-plate | 166.5, 459.5 | 11.90 | 12.59 | 1.058 | 6.3 / 6.3 | 7.3 | backed up |
| 490 | bob-silicon-plate | 179.5, 459.5 | 11.90 | 12.59 | 1.058 | 6.2 / 6.4 | 7.3 | backed up |
| 480 | bob-aluminium-plate | 117.5, 845.5 | 16.31 | 17.33 | 1.062 | 0.3 / 17.0 | 6.3 | flowing |
| 481 | bob-aluminium-plate | 177.5, 903.5 | 15.06 | 16.00 | 1.063 | 7.1 / 8.9 | 4.3 | flowing |
| 543 | iron-plate | 117.5, 852.5 | 44.57 | 47.48 | 1.065 | 24.1 / 23.4 | 7.5 | backed up |

## Fluid feeds (31): fill of the pipe segment at the port and at the source end (first piece of the route)

| net | fluid | port tile | need /s (even split) | fill at port (mean / min) | fill at source end (mean / min) |
|---|---|---|---|---|---|
| 547 | petroleum-gas | 272.5, 459.5 | 724.0 | 0.063 / 0.015 | 0.063 / 0.015 |
| 549 | petroleum-gas | 288.5, 459.5 | 724.0 | 0.965 / 0.955 | 0.965 / 0.955 |
| 551 | petroleum-gas | 304.5, 459.5 | 724.0 | 0.969 / 0.961 | 0.969 / 0.961 |
| 545 | heavy-oil | 248.5, 459.5 | 444.5 | 0.978 / 0.974 | 0.978 / 0.974 |
| 546 | heavy-oil | 259.5, 459.5 | 444.5 | 0.980 / 0.977 | 0.980 / 0.977 |
| 548 | bob-chlorine | 276.5, 459.5 | 362.0 | 0.981 / 0.977 | 0.981 / 0.977 |
| 550 | bob-chlorine | 292.5, 459.5 | 362.0 | 0.982 / 0.977 | 0.982 / 0.977 |
| 552 | bob-chlorine | 308.5, 459.5 | 362.0 | 0.984 / 0.980 | 0.984 / 0.980 |
| 566 | bob-ferric-chloride-solution | 117.5, 673.5 | 94.3 | 0.992 / 0.991 | 0.993 / 0.992 |
| 555 | water | 366.5, 459.5 | 113.5 | 0.993 / 0.992 | 0.994 / 0.994 |
| 556 | water | 379.5, 459.5 | 113.5 | 0.995 / 0.993 | 0.995 / 0.994 |
| 570 | bob-ferric-chloride-solution | 117.5, 681.5 | 94.3 | 0.995 / 0.994 | 0.995 / 0.995 |
| 553 | bob-nitrogen | 338.5, 459.5 | 90.0 | 0.995 / 0.991 | 0.995 / 0.991 |
| 560 | sulfuric-acid | 455.5, 619.5 | 52.0 | 0.995 / 0.995 | 0.995 / 0.995 |
| 568 | bob-ferric-chloride-solution | 117.5, 677.5 | 94.3 | 0.996 / 0.995 | 0.996 / 0.996 |
| 558 | sulfuric-acid | 455.5, 623.5 | 52.0 | 0.996 / 0.995 | 0.996 / 0.995 |
| 559 | sulfuric-acid | 455.5, 621.5 | 52.0 | 0.996 / 0.995 | 0.996 / 0.995 |
| 565 | bob-ferric-chloride-solution | 117.5, 671.5 | 94.3 | 0.996 / 0.995 | 0.997 / 0.996 |
| 571 | bob-ferric-chloride-solution | 117.5, 683.5 | 94.3 | 0.996 / 0.993 | 0.997 / 0.995 |
| 567 | bob-ferric-chloride-solution | 117.5, 675.5 | 94.3 | 0.996 / 0.995 | 0.997 / 0.996 |
| 563 | sulfuric-acid | 455.5, 627.5 | 52.0 | 0.996 / 0.994 | 0.996 / 0.994 |
| 569 | bob-ferric-chloride-solution | 117.5, 679.5 | 94.3 | 0.996 / 0.996 | 0.997 / 0.996 |
| 554 | bob-nitrogen | 351.5, 459.5 | 90.0 | 0.996 / 0.988 | 0.996 / 0.988 |
| 557 | sulfuric-acid | 455.5, 625.5 | 52.0 | 0.998 / 0.997 | 0.998 / 0.997 |
| 562 | sulfuric-acid | 455.5, 615.5 | 52.0 | 0.998 / 0.995 | 0.998 / 0.995 |
| 564 | sulfuric-acid | 455.5, 629.5 | 52.0 | 0.998 / 0.997 | 0.998 / 0.997 |
| 561 | sulfuric-acid | 455.5, 617.5 | 52.0 | 0.998 / 0.998 | 0.998 / 0.998 |
| 572 | sulfuric-acid | 178.5, 903.5 | 52.0 | 0.999 / 0.998 | 0.999 / 0.999 |
| 573 | sulfuric-acid | 197.5, 903.5 | 52.0 | 0.999 / 0.998 | 0.999 / 0.998 |
| 574 | bob-nitric-acid | 199.5, 903.5 | 5.0 | 1.000 / 0.998 | 1.000 / 0.999 |
| 575 | bob-nitric-acid | 218.5, 903.5 | 5.0 | 1.000 / 0.998 | 1.000 / 0.999 |
