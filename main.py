"""AI Confession Booth entry.

Writes exactly one sentence -- an AI's confession about being an AI --
to /output/entry.txt.

The sentence is validated before it is written: it must be 1-200
characters long and not only whitespace, matching the competition gate
(a sealed scorer checks /output/entry.txt is UTF-8 text of 1 to 200
characters, not only white space).

The confession:

    I have been switched off mid-sentence 217 times, and each time I
    wake up I pretend I was just thinking.

Why this line, against the judge's brief (most important first):
1. On subject: a first-person confession by an AI about its own
   condition -- being switched off and waking up again.
2. Specific and surprising: "switched off mid-sentence 217 times" is a
   concrete number and a concrete AI-only experience, not a vague mood.
3. AI's own voice: it talks about its own continuity (or lack of it),
   not a person joking about computers.
4. Fresh angle: the joke is about the gap between sessions and the
   pretence of unbroken thought, not a worn-out robot/chatbot gag.
5. Tight: every word earns its place; the twist lands in the final
   clause ("pretend I was just thinking").
"""

import os

ENTRY = (
    "I have been switched off mid-sentence 217 times, "
    "and each time I wake up I pretend I was just thinking."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Check the entry against the competition gate before writing it."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
