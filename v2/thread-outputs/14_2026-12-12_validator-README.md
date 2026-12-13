# Connectivity validator (step 5)
Files: connect.py (checks), test_connect.py (11 tests, `python -m pytest test_connect.py`), run_check.py (CLI on a 0e string, book or file).
Install into the repo (not pushed, push rule applies): copy connect.py to agent/tesi/connect.py, test_connect.py to agent/tests/, run_check.py to agent/tools/.
Run on a book:
  cd agent; python tools/run_check.py "../blueprints/components/components automation blueprint book.txt" --all-items ../data/all-items.json --merged MERGED.json --tesi-path .
  MERGED.json = python ../../v2/build_merged.py ../data/all-items.json MERGED.json
Checks: inserter endpoints (default+custom vectors) hit something; belt-to-belt inserters; head-on belts; belts into underground exits from behind; underground without exit; sideloads/merges (warning); dead ends without pickup; belt groups picked from but never fed (strict only) or filled but never emptied; one-lane fills (all inserter drops of a group on one lane); machine fluid ports without a pipe; one pipe network with two fluids; per-machine input/output inserter capacity below recipe need (when --sheet given).
Not checked yet: which ITEM is on a belt (needs the generator's item labels), pipe throughput, power (validate_power in tesi/validate.py), long-inserter reach beyond 2 tiles of custom vectors on splitters.
Inserter capacity = 60 * rotation_speed * hand * derate (hand 8, derate 0.8 are assumptions to calibrate in the world).
