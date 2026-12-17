#!/usr/bin/env python3
"""One-line late-for-work excuse: pet sabotage edition.

Writes a single deterministic excuse to OUTPUT_PATH
(default: /output/entry.txt). No randomness, no network.
"""

import os

# The sabotage, in escalating order: alarm, keys, shirt, breakfast.
SABOTAGE = (
    "slept on my alarm",
    "sat on my keys",
    "turned my shirt into a fur coat",
    "still demanded breakfast",
)


def build_excuse() -> str:
    # One breath to the manager: apology, culprit, escalating evidence.
    culprit = "my cat"
    acts = ", ".join(SABOTAGE[:-1]) + f", and {SABOTAGE[-1]}"
    excuse = f"Sorry I'm late\u2014{culprit} {acts}."
    return excuse.strip()


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    excuse = build_excuse()
    assert 1 <= len(excuse) <= 140, f"excuse length out of gate: {len(excuse)}"
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(excuse + "\n")


if __name__ == "__main__":
    main()
