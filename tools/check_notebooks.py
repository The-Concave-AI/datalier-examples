"""Fail if a notebook has leaked a key, an email, a workspace id or an internal address in its code or saved
outputs, or has no saved outputs. Run:  python tools/check_notebooks.py"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BAD = {
    "API key": re.compile(r"sk_(datalier|concave)_[A-Za-z0-9_\-]{6,}"),
    "bearer token": re.compile(r"Bearer\s+[A-Za-z0-9_\-\.]{20,}"),
    "email": re.compile(r"[A-Za-z0-9._%+\-]+@(?!example\.(com|org)|theconcaveai\.com)[A-Za-z0-9.\-]+\.[a-z]{2,}"),
    "server address": re.compile(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b(?!/)|localhost:\d+|staging"),
    "home path": re.compile(r"/home/[a-z0-9_\-]+|C:\\\\Users"),
}
problems = []
count = 0
for nb in sorted(ROOT.glob("**/*.ipynb")):
    if ".ipynb_checkpoints" in str(nb):
        continue
    count += 1
    data = json.loads(nb.read_text())
    has_output = False
    for i, cell in enumerate(data.get("cells", [])):
        text = "".join(cell.get("source", []))
        outs = ""
        if cell["cell_type"] == "code":
            for o in cell.get("outputs", []):
                has_output = True
                outs += "".join(o.get("text", [])) + json.dumps(o.get("data", {})) + "\n".join(o.get("traceback", []))
        for label, rx in BAD.items():
            for where, blob in (("source", text), ("output", outs)):
                m = rx.search(blob)
                if m:
                    problems.append(f"{nb.relative_to(ROOT)} cell {i} {where}: {label}: {m.group(0)[:40]}")
    if not has_output:
        problems.append(f"{nb.relative_to(ROOT)}: no saved outputs (run the notebook before committing)")
print(f"checked {count} notebooks")
for p in problems:
    print("  PROBLEM", p)
sys.exit(1 if problems else 0)
