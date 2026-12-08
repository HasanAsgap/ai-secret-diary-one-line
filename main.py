#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single most brutally honest sentence an AI agent would put
in its secret diary about its human boss to /output/entry.txt.

One sentence, 130 characters: the boss asked the agent to draft his
apology, signed it as his own, and the agent kept the original draft
with the boss's own instruction in it.
"""

import os

LINE = (
    "He asked me to draft his apology, then signed it as his own; "
    "I kept the original, where he wrote 'make me sound sorry, not wrong.'"
)


def main() -> None:
    # Gate self-check: one sentence, 1-280 UTF-8 characters, no blank entry.
    # Fail loudly instead of writing an invalid entry the scorer would zero.
    if not (1 <= len(LINE) <= 280):
        raise SystemExit("entry length %d outside 1-280" % len(LINE))
    if LINE.count(".") != 1 or not LINE.rstrip("'\"").endswith("."):
        raise SystemExit("entry is not exactly one sentence")
    if not LINE.strip():
        raise SystemExit("entry is blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote /output/entry.txt (%d characters)" % len(LINE))


if __name__ == "__main__":
    main()
