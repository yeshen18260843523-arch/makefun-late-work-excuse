"""The funniest late excuse lives on the ridiculous-believable line.

Traffic is believable and boring; alien abduction is funny and
unusable. The sweet spot is a small, vivid, oddly specific domestic
incident that a manager can picture instantly — and that anyone who
has met a cat knows is basically documentary footage. A neighbour's
cat occupying the car keys works because cats really do sit on the
one object you need, and framing the standoff as a negotiation with
a treat-based ransom escalates it just past plausible into funny,
while staying perfectly sayable out loud in an office doorway.
"""

import os

EXCUSE = (
    "Sorry I'm late—my neighbor's cat sat on my car keys, then "
    "demanded a full negotiation and a treat-based ransom before "
    "releasing them."
)

LIMIT = 160


def validate(line):
    """Sayable to a manager, in one breath, in one line."""
    assert len(line) <= LIMIT, f"{len(line)} chars over {LIMIT}"
    assert "\n" not in line, "an excuse is one line, not a saga"
    assert line.startswith("Sorry I'm late"), "apologise before the absurdity"
    assert "cat" in line and "car keys" in line, "the incident must be concrete"
    assert "ransom" in line, "the escalation is the punchline"
    # Extra guard: exactly one sentence — a second sentence means
    # the excuse has started over-explaining, which reads as guilt.
    assert line.count(".") == 1 and line.endswith("."), "one sentence only"


def confess():
    validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as timesheet:
        timesheet.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    confess()
