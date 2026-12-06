#!/usr/bin/env python3
"""Write the four-line game pitch for The Hundred-Play Pitch Jam to /output/entry.txt.

Standard library only, deterministic output: the same four lines every run.
"""

import os

ENTRY = (
    # Exactly four lines: Name, Hook, Core loop, Why replay.
    # The pitch must stay inside the gate: 1-800 characters, at most 120 words.
    "Name: Wrong Number\n"
    "Hook: You run the town's phone switchboard, and every caller is lying about who they want to reach.\n"
    "Core loop: A call rings, you hear two sentences, then drag the plug to one of six jacks before the line goes dead.\n"
    "Why replay: Each run deals a new town of forty callers with new secrets and one hidden scandal to uncover, and callers you misconnect remember you next time.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
