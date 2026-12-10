"""Letter to Your Future Self: One Crypto Lesson.

Writes a single letter (plain text, no trailing newline) to entry.txt.

The letter is the reversal variant: selling was the mistake. It names one
specific moment (Bitcoin sold at $31,000 in the summer of 2023, before the
run to $97,000), states the lesson plainly (fear and wisdom sound exactly
alike at 3 a.m.), says what changed now (write the sell price down before
buying, when calm), and closes on a callback that is the thesis itself:
trust the note, not the night.

Standard library only. Supports both directory conventions:
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR and /input / /output.
"""

import os

LETTER = (
    "Dear future me — I sold my Bitcoin at $31,000 in the summer of 2023 "
    "because it felt wise, and wisdom cost me the run to $97,000. Fear and "
    "wisdom sound exactly alike at 3 a.m. — that's the lesson. Now I write "
    "my sell price down before I buy, when I'm calm and nobody's shouting. "
    "If you're reading this in a crash, trust the note, not the night. The "
    "calm version of us already decided. Love, me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()
