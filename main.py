"""Write the suitcase's one line after the trip to entry.txt.

Winning line from the 12-candidate tournament in NOTES.md: three
suitcase-only grievances in one flat sentence (sat on, shoved overhead,
left unopened by the door), deadpan, accuses the traveller directly.
"""
import os

ENTRY = (
    "You sat on my lid, shoved me overhead, and left me unopened "
    "by the door, still holding your dirty laundry."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "the entry must fit the 160-char gate"
    assert ENTRY.strip(), "the entry must not be only white space"
    assert "\n" not in ENTRY, "the entry is a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
