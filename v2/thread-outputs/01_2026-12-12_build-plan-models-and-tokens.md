# Robot brain 4 at 1.0/s: build plan, models per phase, token costs

## 1. Situation (2026-12-12)

- One 0.2/s module is built and measured: 0.22/s over 2 game hours (110%), milestone 93, 0 brownouts.
- For 1.0/s: 79 of 289 blocks (27%), 964 of 4004 machines (24%), extraction 79%, input connections 23%. Components need x5, upstream x3.55 (142 block copies instead of 40).
- Power is the biggest new fact: the module averages 523 MW, so five modules need about 2.6 GW. The 810 MW coal plant covers about one module.
- Open limits that copying would multiply by five: integrated electronics distribution to the advanced processing board (waits 20%), tinned copper belt-bound, silver/glass one item per lane.
- Project instructions ask for KPIs (footprint, belt length, power, idle time). Today's work is built by copying, so these are measured, not yet optimized.

## 2. Build table, start to finish

| # | Phase | Output | Who does the work | Model | Done when |
|---|---|---|---|---|---|
| 0 | Freeze baseline | STATE.md, tok.py, deny rules in repo | script | Haiku | STATE.md replaces reading analysis docs |
| 1 | Decisions (Joseph) | copy modules vs wider trunks; where the 4 new modules go; second water line; by-product handling; power source for 2.6 GW | decision cards, one at a time | Opus or Fable | 5 answers recorded in STATE.md |
| 2 | Fix 0.2/s limits first | integrated electronics distribution, tinned trunk, 110% margin on every step | diagnosis from status histograms, then edits | Opus or Fable to diagnose, Sonnet to apply | measured 0.22/s with no step under 105% |
| 3 | Optimize the module offline | smaller footprint, shorter belts, fewer idle machines, using adjustable inserter vectors and the planner counts (optimized-1per-s.json: 3035 machines, 23,300 tiles) | solver and validator scripts, layout reasoning | Opus or Fable | validator 0 errors, KPI table beats the current module |
| 4 | Power for 2.6 GW | extra plants or alternative, wired and measured | placement script | Sonnet | brownout 0 at 2x load |
| 5 | Extraction arrays | 1048 to 1328 drills/pumps (+280) | placement script from existing array blueprints | Sonnet writes, Haiku runs | all arrays output at rate |
| 6 | Upstream copies | 40 to 142 blocks, powered | placement script by copies table | Sonnet writes, Haiku runs | every block powered and idle-free |
| 7 | Upstream connections | about 500 new input links, trunks, splitters | route script using the written layout rules (8-tile lines, ultimate splitters, no chained undergrounds) | Sonnet | zero dangling inputs |
| 8 | Component modules x4 | four copies of the 26 component blueprints, connected | placement script | Sonnet writes, Haiku runs | each module at 0.2/s alone |
| 9 | Measure and tune | 2 game hour run, status histogram, fix what waits | one-line poll script, then diagnosis | Haiku polls, Opus or Fable diagnoses | at or above 1.0/s, 110% margin |
| 10 | Validate and export | collision and connection check, .json, 0e blueprint string, KPI table | validate.py plus connectivity check (missing today) | Sonnet | zero collisions, valid connections |
| 11 | Thesis write-up | line-balancing math, KPI comparison, method | writing from analysis docs | Opus or Fable | draft chapters |

Two gaps to close in phase 0 to 2: the validator does not check belt, pipe or inserter connectivity yet (project instructions require it), and the stage-2 tools are unwritten.

## 3. Which model for what

I cannot see prices or limits from here, so this is by task type, not by cost figure. Check your plan's usage page for the real cost ratio.

- Haiku 5.5: running scripts, polling measurements, mechanical edits, listing files, updating STATE.md. Anything where the next step is already decided.
- Sonnet 5.5: writing and fixing placement, routing and audit scripts, applying a known fix, validation, KPI export. The default for phases 4 to 8 and 10.
- Opus 5.5 or Fable 5.2: choosing a layout, finding why a chain waits, balance math, power sizing, thesis text. Use it for the few turns that decide something, then switch down. Switching mid-thread keeps context but each switch re-reads the thread, so switch at phase boundaries, not every turn.

## 4. Token consumption of the project (estimates, 4 chars/token for text, 2.8 for JSON, 1.4 for base64 blueprint strings)

| What | Size | Tokens if read once |
|---|---|---|
| data/all-items.json | 3.4 MB | 1,215,000 |
| 12 uploads in /mnt/project-files/uploads/hearth | 0.5 to 2 MB each | 75,000 to 262,000 each |
| milestones/ (92 folders) | 5.4 MB | the biggest routes.json alone is 136,000 |
| blueprint-book.json | 0.7 MB | 247,000 |
| each blueprint book .txt | 35 to 52 KB | 28,000 to 37,000 each |
| analysis/*.md read whole | 210 KB | about 55,000 |
| TIMELINE.md | 26 KB | 7,000 |
| memory (index + 4 files) | about 11 KB | about 3,000, loaded every session |
| project instructions + session context | about 5 KB | about 1,300, every session |

Where the cost really comes from, in order:

1. One careless read of a big file. A single Read of all-items.json costs more than a full day of normal work.
2. Long threads. The 0.2/s build took about three days of sessions. Every turn re-sends the whole thread, so cost per turn grows with thread age. Compaction helps but loses detail.
3. Repeated rediscovery. Each new thread re-reads analysis docs and memory to learn state (up to 55,000 tokens).
4. Verbose command output (census dumps, audit facts files of 35,000 tokens each, rcon output).
5. Fixed overhead: tool and skill lists from connectors this project does not use (Canva, Gmail, Figma, HR, marketing, design and other plugins). I estimate 20,000 to 35,000 tokens of descriptions per session, cached but still billed at the cache-read rate each turn. I cannot measure this exactly from inside the session.

## 5. What I built to cut it (in /mnt/project-files/token-tools/)

- `tok.py scan DIR` lists files by estimated tokens, so nobody reads a 1M-token file by accident. Measured: repo 3.2M tokens in 488 files, project folder 3.8M in 73.
- `tok.py sec FILE [heading]` lists headings with their token cost, then prints one section only. The 22 KB assessment becomes a 150 to 2,000 token read.
- `tok.py bp FILE` decodes a 0e blueprint or book into entity counts and bounding boxes (about 300 tokens instead of 28,000 to 37,000).
- `tok.py tail CMD` caps command output to about 50 lines.
- `STATE.md`: a 500-token current-state file replacing the multi-doc read at the start of each thread.
- `TOKEN-RULES.md`: nine rules to paste into project instructions and the repo's CLAUDE.md.
- `settings.deny.example.json`: Read deny rules for the huge files (goes in the repo's .claude/settings.json), so the block is enforced, not just advised.

Expected effect, my estimate: a new thread starts at about 5,000 tokens of context instead of 30,000 to 60,000, and the big accidental reads (100,000+) are blocked. Long-thread growth is the one thing scripts do not fix: it needs one phase per thread.

## 6. Do these yourself (settings I cannot change)

1. Turn off connectors and plugins this project does not use (project settings, connectors). Biggest fixed saving.
2. Put TOKEN-RULES.md into the project instructions.
3. Approve copying tok.py, STATE.md, TOKEN-RULES.md and the deny file into the repo (agent/tools/, repo root, .claude/). I did not push: your rule limits pushes to main to blueprint milestones.
4. Start phase threads on the model in the table.
