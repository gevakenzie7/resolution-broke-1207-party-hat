"""Resolution Already Broke entry for the make.fun one-line bounty.

One mechanism only: the no-takeout resolution dies seven minutes
into January, and the narrator pays the courier extra to stay
silent about the party hat. The timestamp is the causal clock,
the extra tip is the cost of the confession, and the sting
lands on the last word: head.
"""

from pathlib import Path

ENTRY = (
    "My resolution was no takeout in January; at 12:07 a.m. on the 1st "
    "I tipped the delivery guy extra for not judging the party hat "
    "still on my head."
)
CAP = 160


def validate(entry: str) -> None:
    # The clock must stay causal: 12:07 on the 1st is what makes
    # "already broke" literal instead of a vague January failure.
    assert "12:07 a.m. on the 1st" in entry, "missing causal timestamp"
    assert "tipped the delivery guy extra" in entry, "missing paid witness"
    assert entry.endswith("head."), "sting must land on the last word"
    assert entry.count(";") == 1, "one scene, one semicolon hinge"


def main() -> None:
    validate(ENTRY)
    assert 1 <= len(ENTRY) <= CAP, f"entry is {len(ENTRY)} chars, cap {CAP}"
    assert "\n" not in ENTRY, "entry must stay one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"wrote {len(ENTRY)}/{CAP} characters to {out}")


if __name__ == "__main__":
    main()
