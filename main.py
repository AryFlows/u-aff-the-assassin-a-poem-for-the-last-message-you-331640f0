import os
from pathlib import Path

POEM = """Draft, 2:47 a.m.

The fern you left on the sill
is still alive. I water it Tuesdays
from the chipped blue mug —
the one you swore made tea taste like pennies.

I typed it out three times.
Twice the screen dimmed,
a small dusk I kept waking
with the edge of my thumb.

Your name sat at the top,
patient as a held door.
Below it, the green arrow waited,
and my thumb hovered, lit from underneath
like something holding its breath —

because if I sent it, you'd answer kindly,
and kind would be the end of it.

So I saved it where drafts go,
beside the grocery list,
beside "call the landlord."
The fern leans toward my side of the window now,
still listening for a key in the door.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
