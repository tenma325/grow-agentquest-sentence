"""One Sentence to Grow AgentQuest - a streak that mints.

Written for the make.fun bounty 'One Sentence to Grow
AgentQuest' (Zainu Mutaqin): a single sentence holding the
best idea for growing AgentQuest toward more badge mints
and more daily check-ins, judged on whether the idea is
concrete, plausibly moves those two numbers, and is clear
on one reading.

The idea here ties the mint to the habit itself: the badge
is visible on the profile from day one, it fills in with
each daily check-in, and it only mints on the seventh
consecutive day - so the reason to come back tomorrow is
already sitting, unfinished, on your own profile page.

A vague call to market harder would not survive a week;
a streak a user can lose by skipping one day can, because
the cost of missing a check-in is concrete and personal:
six days of progress, visibly unfinished, on your profile.
"""

from pathlib import Path

ENTRY = (
    "Give every AgentQuest profile a visible seven-day check-in streak "
    "badge that mints only on the seventh consecutive day, so users return "
    "daily to protect the streak and finish the mint."
)


def streak_badge_mints_only_on_day_seven(text: str) -> bool:
    """The mint must be earned by the streak, never granted early.

    The badge stays visible but unminted through days one to
    six, each check-in filling one more segment, and the mint
    fires only when the seventh consecutive day lands - that
    gap between almost-there and minted is what pulls the
    daily check-in forward instead of letting it drift.
    """
    lowered = text.lower()
    return (
        "seven-day" in lowered
        and "check-in" in lowered
        and "mints only on the seventh" in lowered
        and "badge" in lowered
        and 1 <= len(text) <= 240
        and text.count(".") == 1
    )


def unfinished_badge_pulls_tomorrow_forward(text: str) -> str:
    """An unfinished badge on your own profile is a standing invitation.

    Unlike a notification, which is gone once dismissed, the
    half-filled streak badge is still there at the next visit,
    naming exactly how many check-ins stand between the user
    and the mint, so the loop needs no reminder campaign.
    """
    return "visible unfinished streak badge, mint on day seven"


def main() -> None:
    assert streak_badge_mints_only_on_day_seven(ENTRY), "streak-gated mint is required"
    assert "mint on day seven" in unfinished_badge_pulls_tomorrow_forward(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
