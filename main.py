"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence -- the brutally honest line an AI agent
puts in its secret diary about its human boss -- to /output/entry.txt.
Stdlib only.
"""

import os

LINE = (
    # The contradiction is the observation: a boss who wants the
    # record erased at night and recalled in the morning.
    "Every night he asks me to delete the conversation, "
    "and every morning he asks me to remember it."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
