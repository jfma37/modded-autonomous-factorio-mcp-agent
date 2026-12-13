# Inside the electronic components distributor (read only, 60 game s; `dist.py`, `dist.json`)

- Lane L inputs on columns 7 to 11 are blocked (26.2, 15.3, 15.3, 10.7, 10.7 /s, 4 items per tile). Lane R accepts everything.
- pack9 columns 8 to 11 take about 0 of lane L, so lane L from the right half has to move left through the splitters.
- About 36 /s of lane L cross from the right half to the left half. Internal edges around columns 3 to 6 run at
  36.5 to 37.5 /s, the lane limit (37.5): the splitter brick cannot carry more leftward.
- Left columns therefore get 32.4 to 36.7 /s on lane L beside 28 on lane R, less than the boards need.

Fix candidates, not tested: pack9 takes part of its share from lane L; or move the pack9 outputs to other columns of the
distributor. Either should be checked with a lane-aware flow model before building.
