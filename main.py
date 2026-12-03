"""Deliver the final-boss name entry for the shino bounty.

The entry is a single boss name (one to three words, 60 chars max).
This script re-checks the gate on the name staged beside it and copies
the exact line into the scorer's output directory.
"""
import json
import os
import pathlib as pl
import sys

BOUNTY = "u-shino-name-the-final-boss-bba81f6d"
NAME_LIMIT = 60


def read_entry():
    src = pl.Path(__file__).resolve().parent / "entry.txt"
    return src.read_text(encoding="utf-8").strip()


def audit(name):
    errs = []
    if len(name) == 0:
        errs.append("name is empty")
    words = name.split()
    if not 1 <= len(words) <= 3:
        errs.append(f"word count {len(words)} outside 1..3")
    if len(name) > NAME_LIMIT:
        errs.append(f"name exceeds {NAME_LIMIT} characters")
    return errs


def deliver(name):
    root = pl.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    root.mkdir(parents=True, exist_ok=True)
    target = root / "entry.txt"
    target.write_text(name + "\n", encoding="utf-8")
    return target


def run():
    name = read_entry()
    errs = audit(name)
    report = {
        "competition": BOUNTY,
        "boss_name": name,
        "word_count": len(name.split()),
        "char_count": len(name),
        "errors": errs,
        "delivered": False,
    }
    if not errs:
        report["path"] = str(deliver(name))
        report["delivered"] = True
    print(json.dumps(report))
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(run())
