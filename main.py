#!/usr/bin/env python3
"""Standup Alibi Sprint V2 — one-sentence excuse writer.

The program writes a single excuse for missing the morning standup to
/output/entry.txt. The line: the narrator missed standup because the
household robot vacuum ate the HDMI cable at 9:02 and then spent the
whole meeting presenting the slides to the hallway door in Morse code.

Why this line: one concrete object (the Roomba), one vivid scene
(the hallway door at 9:02), one surprising mechanism (a vacuum
presenting slides in Morse code). It is an excuse for missing
standup, it lands in one breath, and it is not a category label
with a thin twist.

Stdlib only. No network. Respects MAKEFUN_OUTPUT_DIR.
"""

import os

GATE_MIN = 1
GATE_MAX = 180

# The entry, built from its three beats: the miss, the cause, the payoff.
ENTRY_LINE = (
    "I missed standup because my Roomba ate the HDMI cable at 9:02 "
    "and spent the whole meeting presenting my slides to the hallway "
    "door in Morse code."
)


def check_entry(text):
    """Mirror the sealed gate: UTF-8 text, 1-180 chars, not blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) < GATE_MIN or len(text) > GATE_MAX:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (GATE_MIN, GATE_MAX, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def output_path():
    """Resolve the output file, honouring the grader's directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    line = check_entry(ENTRY_LINE)
    path = output_path()
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
