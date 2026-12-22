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
| 1 | 246.1 | 246.1 | 7 | 0 | 1624 | 3279 | 4306 | 0 | 251 | 0 | 0 |
| 2 | 368.0 | 368.0 | 7 | 0 | 1453 | 5138 | 1933 | 0 | 765 | 0 | 0 |
| 3 | 439.0 | 439.0 | 7 | 1 | 1338 | 6061 | 1106 | 0 | 669 | 0 | 0 |
| 4 | 457.0 | 457.0 | 7 | 16 | 1197 | 6332 | 884 | 0 | 620 | 0 | 0 |
| 5 | 448.9 | 448.9 | 7 | 27 | 1207 | 6183 | 898 | 0 | 755 | 0 | 0 |
| 6 | 438.6 | 438.6 | 7 | 28 | 1310 | 6087 | 788 | 0 | 961 | 0 | 0 |
| 7 | 445.8 | 445.8 | 7 | 31 | 1308 | 6255 | 589 | 0 | 992 | 0 | 0 |
| 8 | 459.0 | 459.0 | 7 | 36 | 1320 | 6439 | 458 | 0 | 939 | 0 | 0 |
| 9 | 466.4 | 466.4 | 7 | 42 | 1331 | 6516 | 393 | 0 | 927 | 0 | 0 |
| 10 | 462.0 | 462.0 | 7 | 42 | 1268 | 6417 | 357 | 0 | 1062 | 0 | 0 |

Status columns are machine samples (1306 machines x 6 samples per minute).
