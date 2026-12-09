"""Copy the phone's line to the grader output directory."""

import os
import shutil

ENTRY = "entry.txt"


def paths():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return src, os.path.join(folder, ENTRY)


def main():
    src, dst = paths()
    if os.path.getsize(src) == 0:
        raise ValueError("entry.txt is empty, nothing to submit")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
