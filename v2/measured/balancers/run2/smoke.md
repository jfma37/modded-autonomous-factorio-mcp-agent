# Smoke test, 10 game minutes

Gate: **passed**

- one electric network: yes
- no machine in no_power: yes
- power below 805 MW: yes
- every fluid network filled after 5 min: yes
- no machine in other status: yes
- first robot brains delivered: yes

- boundary loaders with an empty belt in front at minute 5: 0 of 70
- first robot brain within 180 s of plant start
- robot brains in the last 60 s: 42

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 234.0 | 234.0 | 7 | 0 | 894 | 3216 | 4427 | 0 | 193 | 0 | 0 |
| 2 | 377.5 | 377.5 | 7 | 0 | 802 | 5193 | 1922 | 0 | 721 | 0 | 0 |
| 3 | 431.8 | 431.8 | 7 | 1 | 784 | 5995 | 1105 | 0 | 736 | 0 | 0 |
| 4 | 454.0 | 454.0 | 7 | 15 | 814 | 6299 | 886 | 0 | 651 | 0 | 0 |
| 5 | 444.8 | 444.8 | 7 | 26 | 841 | 6127 | 919 | 0 | 790 | 0 | 0 |
| 6 | 436.1 | 436.1 | 7 | 29 | 832 | 6077 | 835 | 0 | 924 | 0 | 0 |
| 7 | 441.0 | 441.0 | 7 | 29 | 848 | 6176 | 637 | 0 | 1023 | 0 | 0 |
| 8 | 456.2 | 456.2 | 7 | 35 | 1068 | 6440 | 445 | 0 | 951 | 0 | 0 |
| 9 | 464.4 | 464.4 | 7 | 40 | 1142 | 6492 | 383 | 0 | 961 | 0 | 0 |
| 10 | 455.9 | 455.9 | 7 | 42 | 1110 | 6365 | 344 | 0 | 1127 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
