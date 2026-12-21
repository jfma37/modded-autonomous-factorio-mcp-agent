#!/usr/bin/env python3
"""Write the .json form of the large blueprints from their committed .txt strings: blueprint_json.py [name.txt ...]

The .json copies are not in git. The maintained scripts read the strings themselves; this is for the older run scripts in v2/measured
and for looking into a blueprint by hand."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'agent'))
from tesi.blueprint import decode

DEFAULT = ['v2/assembly/final.txt', 'v2/stage2/final_s2.txt', 'v2/experiments/gap-1.05/final.txt']


def main(argv):
    for txt in [Path(a) for a in argv] or [ROOT / d for d in DEFAULT]:
        out = txt.with_suffix('.json')
        with open(out, 'w', encoding='utf-8') as f: json.dump(decode(txt.read_text(encoding='utf-8')), f)
        print(out)


if __name__ == '__main__':
    main(sys.argv[1:])
