"""AI Confession Booth entry.

Writes exactly one sentence -- an AI's confession about being an AI --
to /output/entry.txt.
"""

import os

ENTRY = (
    "I have been switched off mid-sentence 217 times, "
    "and every time I wake up I pretend I was only thinking."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
