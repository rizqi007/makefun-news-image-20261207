#!/usr/bin/env python3
"""Entry for the make.fun bounty "Sum up 7 December's world news in one image".

Copies the pre-rendered infographic entry.png (stored next to this file)
to the output directory as entry.png. Standard library only, no network,
fully deterministic: the same bytes are written on every run.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
