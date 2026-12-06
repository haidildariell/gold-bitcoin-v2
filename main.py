"""Gold or Bitcoin: One Line, One Year Out -- entry writer.

Writes the one-line entry to entry.txt inside the output directory:
  /output by default, or $MAKEFUN_OUTPUT_DIR when set (local runs).
Standard library only; no network, no dynamic code.
"""

import os

PICK = "Gold"
EVIDENCE = (
    "Bitcoin fell 27% on a single NSA warning about quantum computers"
)
SECOND_BEAT = "gold has survived every machine yet"
IMAGE = "a bar in a grandmother's safe"


def build_entry():
    return "%s: %s; %s, %s." % (PICK, EVIDENCE, SECOND_BEAT, IMAGE)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    entry = build_entry()
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("wrote %s (%d chars)" % (path, len(entry)))


if __name__ == "__main__":
    main()
