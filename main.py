"""A worn-out wallet leaves its owner a one-star Yelp review.

The whole entry is a single line: the wallet rates the human who keeps
emptying it, with the kind of receipts only the wallet itself would know.
"""

from pathlib import Path

# Revised review, after drafting five candidates and judging them hard.
# The winners' ingredients: a payday-to-Tuesday starvation arc only a
# wallet feels, two receipts only a wallet keeps (the 40% oat-latte tip,
# the forgotten subscriptions), and a closing turn where the owner
# interrogates the wallet about money he spent himself. The star row up
# front gives it instant Yelp energy before a single word is read.
REVIEW = (
    "★☆☆☆☆ Stuffed on payday, starving by Tuesday: he tips 40% on oat "
    "lattes, forgets three subscriptions, then asks me where the rent went."
)

MAX_CHARS = 199


def main() -> None:
    line = REVIEW.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"review is {len(line)} chars"
    assert "\n" not in line, "the review must stay on one line"

    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        # Local runs may not be able to create /output; fall back to the
        # current directory so the entry can still be inspected by hand.
        Path("entry.txt").write_text(line + "\n", encoding="utf-8")

    print(line)


if __name__ == "__main__":
    main()
