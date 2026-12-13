# Smoke test, 10 game minutes

Gate: **passed**

- one electric network: yes
- no machine in no_power: yes
- power below 805 MW: yes
- every fluid network filled after 5 min: yes
- no machine in other status: yes
- first robot brains delivered: yes

- boundary loaders with an empty belt in front at minute 5: 0 of 70
- first robot brain within 240 s of plant start
- robot brains in the last 60 s: 43

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 225.6 | 225.6 | 7 | 0 | 1537 | 3069 | 4572 | 0 | 195 | 0 | 0 |
| 2 | 360.2 | 360.2 | 7 | 0 | 1366 | 4935 | 2182 | 0 | 719 | 0 | 0 |
| 3 | 418.2 | 418.2 | 7 | 0 | 1288 | 5723 | 1277 | 0 | 836 | 0 | 0 |
| 4 | 416.1 | 416.1 | 7 | 16 | 1273 | 5800 | 943 | 0 | 1093 | 0 | 0 |
| 5 | 440.7 | 440.7 | 7 | 31 | 1274 | 6110 | 802 | 0 | 924 | 0 | 0 |
| 6 | 450.4 | 450.4 | 7 | 34 | 1261 | 6336 | 683 | 0 | 817 | 0 | 0 |
| 7 | 469.4 | 469.4 | 7 | 35 | 1236 | 6562 | 567 | 0 | 707 | 0 | 0 |
| 8 | 464.4 | 464.4 | 7 | 37 | 1248 | 6470 | 545 | 0 | 821 | 0 | 0 |
| 9 | 455.3 | 455.3 | 7 | 41 | 1279 | 6383 | 565 | 0 | 888 | 0 | 0 |
| 10 | 449.1 | 449.1 | 7 | 43 | 1289 | 6259 | 538 | 0 | 1039 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
