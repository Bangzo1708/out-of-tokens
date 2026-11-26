"""Out of Tokens, Mid-Sentence -- make.fun entry.

Writes one line to /output/entry.txt: the error message an AI agent
shows when it runs out of tokens mid-sentence. Deterministic: no
randomness, no network, no clock. The line is a fixed constant.
"""

import os

# The chosen line (90 characters). The joke is meta and self-contained:
# the error message itself spent the last token, so -- flatly, in the
# tone of a real error message -- there will be no further errors.
ENTRY = (
    "Error: token balance 0. "
    "This message cost the last token. "
    "There will be no further errors."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
