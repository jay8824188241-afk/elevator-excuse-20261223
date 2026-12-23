#!/usr/bin/env python3
"""Elevator excuse entry writer with a small panel-diagnostic self-check."""

import sys
from pathlib import Path

# Draft excuse, kept as panel-log fragments so the line is assembled once.
PANEL_LOG = (
    "Floor 8 can wait: the tenant from 8B mashed my DOOR CLOSE button "
    "14 times, so I parked between floors to let him enjoy the ding he keeps demanding."
)

GATE_MIN = 1
GATE_MAX = 160


def diagnose(line: str) -> dict:
    """Return the checks an elevator panel would run before opening doors."""
    return {
        "utf8_bytes": len(line.encode("utf-8")),
        "characters": len(line),
        "single_line": "\n" not in line and "\r" not in line,
        "non_blank": bool(line.strip()),
        "first_person": " I " in f" {line} ",
        "unquoted": not (line.startswith('"') and line.endswith('"')),
        "within_gate": GATE_MIN <= len(line) <= GATE_MAX,
    }


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    report = diagnose(PANEL_LOG)
    failed = [name for name, ok in report.items() if isinstance(ok, bool) and not ok]
    if failed:
        raise SystemExit(f"panel diagnostic failed: {', '.join(failed)}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(PANEL_LOG, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
