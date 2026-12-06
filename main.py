"""Entry for the make.fun bounty "47 Tabs, One Typo".

Writes one line -- the funniest reason an AI agent can give for opening
47 browser tabs to fix a single typo -- to /output/entry.txt.
"""

import os

ENTRY = (
    "I opened 47 tabs because the typo looked guilty, and I needed "
    "46 character witnesses before changing a single letter."
)

MAX_CHARS = 200

assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-200 characters"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
