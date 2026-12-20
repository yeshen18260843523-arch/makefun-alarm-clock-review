"""A dawn betrayal, reviewed in one line."""

PAST_SELF_VERDICT = (
    "★☆☆☆☆ Past Me set this for 6 a.m. like a traitor; "
    "Present Me woke up and immediately filed for divorce."
)


def publish_review() -> str:
    review = PAST_SELF_VERDICT.strip()
    if not len(review) < 140:
        raise ValueError(f"review too long: {len(review)} chars")
    if "★" not in review:
        raise ValueError("review needs its star rating")
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(review + "\n")
    print(review)
    return review


if __name__ == "__main__":
    publish_review()
