"""Letter to Your Future Self: One Crypto Lesson.

Writes a single letter (plain text, no trailing newline) to entry.txt.

The letter is the reversal variant: holding was the mistake. It names one
specific moment (3.2 SOL held from $180 down to $22), states the lesson
plainly (pride wearing the name of conviction), says what changed now
(sell a little scared, a little greedy), and closes on a callback that is
the thesis itself: letting go is also a kind of holding on.

Standard library only. Supports both directory conventions:
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR and /input / /output.
"""

import os

LETTER = (
    "Dear future me — The crowd told me holding was brave, so I held "
    "3.2 SOL from $180 all the way to $22 and called it conviction. "
    "It wasn't. It was pride wearing a nicer name. The lesson: sometimes "
    "the brave thing is admitting you're wrong while there's still "
    "something left to save. Now I sell a little when I'm scared and a "
    "little when I'm greedy. Letting go is also a kind of holding on. "
    "Love, me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()
