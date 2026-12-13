# Smoke test, 10 game minutes

Gate: **passed**

- one electric network: yes
- no machine in no_power: yes
- power below 805 MW: yes
- every fluid network filled after 5 min: yes
- no machine in other status: yes
- first robot brains delivered: yes

- boundary loaders with an empty belt in front at minute 5: 0 of 68
- first robot brain within 240 s of plant start
- robot brains in the last 60 s: 48

| minute | demand MW | production MW | lowest boiler coal | brains | UPS | working | item short | fluid short | full output | no power | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 222.3 | 222.3 | 7 | 0 | 1425 | 3048 | 4249 | 0 | 167 | 0 | 0 |
| 2 | 349.9 | 349.9 | 7 | 0 | 1276 | 4743 | 2088 | 0 | 633 | 0 | 0 |
| 3 | 353.7 | 353.7 | 7 | 0 | 1265 | 4863 | 1361 | 0 | 1240 | 0 | 0 |
| 4 | 363.3 | 363.3 | 7 | 11 | 1273 | 5006 | 1042 | 0 | 1416 | 0 | 0 |
| 5 | 364.3 | 364.3 | 7 | 26 | 1257 | 5036 | 855 | 0 | 1573 | 0 | 0 |
| 6 | 407.6 | 407.6 | 7 | 19 | 1240 | 5798 | 388 | 0 | 1278 | 0 | 0 |
| 7 | 470.6 | 470.6 | 7 | 38 | 1158 | 6696 | 128 | 0 | 640 | 0 | 0 |
| 8 | 493.6 | 493.6 | 7 | 46 | 1139 | 6915 | 130 | 0 | 419 | 0 | 0 |
| 9 | 487.4 | 487.4 | 7 | 50 | 1160 | 6787 | 219 | 0 | 458 | 0 | 0 |
| 10 | 478.2 | 478.2 | 7 | 48 | 1159 | 6721 | 227 | 0 | 516 | 0 | 0 |

Status columns are machine samples (1,244 machines x 6 samples per minute).
