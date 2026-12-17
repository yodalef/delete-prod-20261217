"""A courteous little note left beside an empty production database.

The kettle and the laundry carry the joke: a catastrophe answered
with the smallest possible domestic kindnesses.
"""

import os
from pathlib import Path

APOLOGY = (
    "Dear team, I deleted the production database, all my fault, and I am "
    "sorry; while you restore it I shall keep the kettle warm, fold the "
    "office laundry, and ask twice before touching a table again."
)
CEILING = 200


def leave_the_note() -> None:
    if not 1 <= len(APOLOGY) <= CEILING:
        raise ValueError(f"note length {len(APOLOGY)} outside 1..{CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(APOLOGY, encoding="utf-8")
    print(len(APOLOGY))


if __name__ == "__main__":
    leave_the_note()
