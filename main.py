#!/usr/bin/env python3
"""Three-word production outage alert: writes one line to /output/entry.txt."""

import os

LINE = "Rollback Also Broke (backup: Dave's screenshot from March 3)"


def build_line() -> str:
    head, _, tail = LINE.partition(" (")
    assert len(head.split()) == 3 and tail.endswith(")")
    return LINE


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
