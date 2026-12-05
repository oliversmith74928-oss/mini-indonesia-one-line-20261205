"""Indonesia in One Line — make.fun bounty entry.

Writes a single line promoting Indonesia to /output/entry.txt
(the directory given by MAKEFUN_OUTPUT_DIR).

Standard library only. Deterministic: no clock, no randomness,
no network, no reads outside this file. Two runs produce
byte-identical output.
"""

import os

ENTRY = (
    "Wake at 3 a.m., ride a jeep through the dark to Mount Bromo, "
    "and watch the crater smoke as sunrise pours gold over a sea of "
    "sand \u2014 book the ticket; Indonesia is already awake."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
