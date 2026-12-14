"""Life with an AI assistant: perfect memory for everything except
the reason you opened the fridge, which feels uncomfortably familiar.
"""

import os

LINE = (
    "My AI assistant remembers everything except why I opened the fridge, "
    "which is also exactly how my own brain works."
)


def ai_life() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 114 characters, fridge included


if __name__ == "__main__":
    ai_life()
