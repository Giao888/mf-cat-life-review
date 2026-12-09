"""A cat's one-line review of its human's life choices.

Entry for make.fun's "Your Cat's One-Line Review of Your Life Choices"
bounty. Writes one line -- the review the cat itself would write about
its human -- to /output/entry.txt (or to the directory named by
MAKEFUN_OUTPUT_DIR when the harness sets it).

The voice: the cat judges the human's career, hours and money by the
only metric that matters to a cat -- who actually provides the salmon,
and who merely talks about providing.
"""

import os
import sys

# The review, in the cat's own voice: two stars, and the reason is the
# salmon. The turn lands on the last word -- crumbs -- where the cat
# redefines "providing" on its own terms. 159 characters, one line.
REVIEW = (
    "Two stars. He works fourteen hours a day to afford salmon he then "
    "eats himself, and calls this 'providing'. I provide the purring; "
    "he provides the crumbs."
)

MAX_CHARS = 199


def entry_text() -> str:
    """Return the one-line review, validated against the gate."""
    text = REVIEW.strip()
    if not text:
        raise ValueError("review must not be empty")
    if not text.strip():
        raise ValueError("review must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"review is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    text.encode("utf-8")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
