"""Text From Dad entry: one dad reply, at most 160 characters.

Candidate lines drafted fresh for this entry, and why two were cut:

1. CHOSEN (below): a dad dictating to his phone, punctuation and all,
   insisting he is not lost. The voice-to-text format is instantly
   dad-on-a-phone (authenticity), the scenic-route denial escalates,
   and "again" implies a whole family history in one word. It avoids
   the crowded thermostat / tire-pressure / location-sharing angles.

2. CUT: "No, I won't Venmo you. I raised you, fed you, and taught you
   to change a tire. That's $180,000 of free stuff and you still owe
   me a socket wrench." Specific and blunt, but the accounting-rant
   shape reads written-for-the-internet and the laugh arrives late.

3. CUT: "Can't. I'm at the hardware store. Third trip today. This
   project has a loyalty card now and it's earning points faster than
   you did in school." Concrete, but hardware-store dad is a familiar
   angle and the school-points twist needs a beat too long to land.
"""

import os
from pathlib import Path

LINE = (
    "Son comma I am not lost period I am taking the scenic route "
    "your mother hates period Do not call the highway patrol again "
    "period Love Dad"
)

MAX_CHARS = 160


def output_path() -> Path:
    """Where the grader reads the entry: $MAKEFUN_OUTPUT_DIR/entry.txt,
    falling back to the harness default /output/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
