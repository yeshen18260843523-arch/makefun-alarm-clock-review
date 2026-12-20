"""A tiny product-review dispatch from the snooze-button trenches."""

from pathlib import Path

SNOOZE_BLURB = "★★☆☆☆ Great at waking the whole building, terrible at accepting that the snooze button is my love language."
CHARACTER_CEILING = 140


def blurb_is_tight_enough(candidate: str) -> bool:
    return 0 < len(candidate) < CHARACTER_CEILING and "\n" not in candidate


def publish_review() -> None:
    assert blurb_is_tight_enough(SNOOZE_BLURB), "review blurb must stay under 140 characters"
    if "★" not in SNOOZE_BLURB or "snooze" not in SNOOZE_BLURB.lower():
        raise ValueError("a snooze-button review needs its stars and its snooze")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(SNOOZE_BLURB + "\n", encoding="utf-8")
    print(SNOOZE_BLURB)


if __name__ == "__main__":
    publish_review()
