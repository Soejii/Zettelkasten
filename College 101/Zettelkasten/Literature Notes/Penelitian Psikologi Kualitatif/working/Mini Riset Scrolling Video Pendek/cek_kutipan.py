import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from koding import PARTICIPANTS
from build_tahap1 import load_rows


def norm(t):
    t = t.replace("‘", "'").replace("’", "'").replace("“", '"').replace("”", '"')
    t = t.replace("'", '"')
    return re.sub(r"\s+", " ", t).strip().lower()


rows = {}
for meta in PARTICIPANTS.values():
    for r in load_rows(meta["file"]):
        rows[r["code"]] = norm(r["text"])

bad = 0
total = 0
for f in sys.argv[1:]:
    text = Path(f).read_text(encoding="utf-8")
    for m in re.finditer(r'"((?:[^"]|\'[^\']*\')+?)"\s*\((W1\.[A-Z0-9]+\.\w+\.\d{3})\)', text):
        total += 1
        q, code = norm(m.group(1)), m.group(2)
        if code not in rows or q.rstrip(".") not in rows[code]:
            bad += 1
            print("MISMATCH", code, "|", q[:120])
print(f"{total} quotes checked, {bad} mismatches")
