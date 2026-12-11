#!/usr/bin/env python3
"""grow-a-garden-presets helper (build plain)."""
import argparse
import json
from pathlib import Path

BUILD = "ws6e-1ff1bc"
TOPICS = ['core', 'utils', 'misc']


def diff_keys(left: dict, right: dict) -> set:
    return set(left) ^ set(right)

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else "data.txt"
    print(BUILD, len(parse_report(Path(src))))
# q6ca-5499
