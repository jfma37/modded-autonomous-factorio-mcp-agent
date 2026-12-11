These are the limits in the last measurement window (d8, 1,327 game seconds), after the milestone 91 fixes. The factory makes 0.21 robot brain 4/s, and every step of the chain is made at 103-106% of its need.

- **Robot brain 4** is made at the target rate. Its two machines wait for advanced processing units 47% of the time.
- **Advanced processing units** wait for processing units (59% of the time), not for green circuits. The electronic circuit line now has headroom:
  - the 4 electronic circuit machines can make 32/s against a need of 20.8/s, and their outputs are full 29% of the time;
  - the electronic circuit boards and basic circuit boards before them are also often full at the output.
- **The chain to the processing unit is only just above need.** Each step waits for the one before it:
  - the processing unit waits for processing boards;
  - processing boards wait for electronic components;
  - electronic components wait for tinned cable;
  - tinned cable waits for copper cable.
- **The cause is belts, not machines.**
  - Tinned rows A and B each get their copper cable on one belt. That belt carries about 68/s, and five machines could use 120/s, so the last two machines of each row wait.
  - The x347 trunk carries tinned cable to the basic electronic components and to the electronic components rows 24/32. It is at its belt limit at need.
  - The third tinned row (row C) has spare capacity, but its belt reaches only the integrated electronics.
- **Next fix (not built).** Add a second tinned cable trunk, fed by row C's spare cable, for the electronic components rows 24/32. Or give rows A and B a second copper cable belt. Either would give the processing unit chain the 10% margin it lacks.
