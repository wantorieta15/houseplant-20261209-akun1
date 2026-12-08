"""Your Houseplant's One-Line Review of You — entry program (Akun 1).

The houseplant rates its owner: three stars. The watering log is
the evidence — three waterings in 41 days, then one panicked flood
that drowned the pot as an apology. The plant is damp, confused,
and somehow still alive, which is the whole review in one line.
"""

import os


class WateringLog:
    """The plant's own record of how often it was watered."""

    def __init__(self, waterings, days):
        self.waterings = waterings
        self.days = days

    def drought_gap(self):
        """Average days between waterings, rounded down."""
        if self.waterings <= 0:
            return self.days
        return self.days // self.waterings

    def verdict(self):
        """Short verdict from the gap: neglected, then overwatered."""
        if self.drought_gap() >= 10:
            return "drowned me in one panicked apology"
        return "watered me on schedule"


class PlantReview:
    """One-line review: stars, watering record, current state."""

    STARS = 3
    WATERINGS = 3
    DAYS = 41
    CONDITION = "damp, confused, and somehow still alive"

    def __init__(self):
        self.log = WateringLog(self.WATERINGS, self.DAYS)

    def text(self):
        """Compose the single-line review from its parts."""
        opening = "Three stars."
        record = (
            "Watered me %d times in %d days, then %s."
            % (self.log.waterings, self.log.days, self.log.verdict())
        )
        closing = "I am %s." % self.CONDITION
        return " ".join([opening, record, closing])


def main():
    review = PlantReview()
    entry = review.text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
