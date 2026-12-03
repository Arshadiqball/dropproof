"""An answer is kept only when it does not depend on the top source."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['leaveoneout']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import leaveoneout

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, sources):
    def answer_fn(rows):
        return rows[0] if rows else "empty"
    report = leaveoneout.compare(sources, answer_fn)
    if report["depended"]:
        return _refuse(report["removed"])
    return _keep(directory, report["without_top"])
