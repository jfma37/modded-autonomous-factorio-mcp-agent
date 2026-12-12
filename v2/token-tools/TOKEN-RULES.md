# Token rules (paste into project instructions and the repo CLAUDE.md)

1. Start every session by reading ONLY `STATE.md` (target ~1.5k tokens). Never read analysis/*.md whole: run `python tools/tok.py sec FILE` to list headings with token cost, then `sec FILE "heading"` for one section.
2. Never open these (they cost 40k to 1.2M tokens each): data/all-items.json, milestones/**/routes.json, milestones/**/blueprint.json, blueprint books (.txt, base64). For a blueprint use `tok.py bp FILE` (entity counts and bounding box, ~300 tokens). For item data use a one-line python lookup, not Read.
3. Every shell/RCON command that can print more than ~60 lines goes through `tok.py tail CMD` or `| head -40`. Scripts print a summary line plus a path to the full output file; read that file only on failure.
4. Scripts return numbers, not data: measured rate, machine status histogram, list of the first 10 offenders. Full dumps go to analysis/out/ and are not read.
5. Polling (measure windows, 2 h runs): one script call that waits and returns a single line; never a loop of calls.
6. One phase per thread. End a phase by updating STATE.md (replace, do not append), commit, start a new thread. Do not carry a thread across phases.
7. Memory files: replace outdated lines, keep each under 4 KB. Do not log history there (git TIMELINE already has it).
8. Do not re-run a validation or audit when no file changed since it passed.
9. Replies to Joseph: result first, under 80 words unless he asked a question.

9. `STATE.md` is the local hand-off note of the current work. It is replaced each phase and is not committed (listed in .gitignore).
