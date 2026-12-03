"""leaveoneout — show the answer when the top source is removed."""
from __future__ import annotations


def compare(sources: list[str], answer_fn) -> dict:
    if not sources:
        raise ValueError("sources required")
    full = answer_fn(list(sources))
    reduced = answer_fn(list(sources[1:]))
    return {"with_top": full, "without_top": reduced, "depended": full != reduced, "removed": sources[0]}
