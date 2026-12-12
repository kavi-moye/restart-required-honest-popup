"""The brutally honest 'Restart Required to Install Updates' popup.

The judge wants an instant laugh, painful realism, worst-possible timing,
and vivid specifics. Generic "please restart your computer" lines die on
all four, so the keeper names exactly what is about to be lost and admits
what the update will and will not do.
"""

from pathlib import Path

LIMIT = 199

# Drafts I weighed. The polite one is what real popups say, which is the
# problem. The tabs-only one is relatable but every entrant will write it.
# The keeper adds the confession: nothing visibly improves, something breaks.
CANDIDATES = [
    "Restart required to install updates. Please save your work and restart.",
    "Restart now? Your 40 unsaved tabs say no. We are asking anyway.",
    (
        "Restart required: this update fixes nothing you'll notice, breaks "
        "one thing you will, and must happen now — your unsaved deck, 40 "
        "tabs and fragile VPN have been notified and are taking it bravely."
    ),
]


def score(line: str) -> int:
    """Rough stand-in for the judge's criteria, used to pick a draft."""
    points = 0
    lowered = line.lower()
    if "restart required" in lowered:
        points += 3  # plainly the popup being rewritten
    for concrete in ("tabs", "deck", "vpn", "unsaved"):
        if concrete in lowered:
            points += 1  # vivid specificity about the interrupted work
    if "fixes nothing" in lowered or "breaks" in lowered:
        points += 3  # the honesty that stings
    if "please save your work" in lowered:
        points -= 3  # the stock wording everyone is sick of
    if len(line) <= LIMIT:
        points += 1
    return points


def choose() -> str:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    best = ranked[0]
    assert "\n" not in best, "the entry must be one line"
    assert 1 <= len(best) <= LIMIT, f"line is {len(best)} chars, limit {LIMIT}"
    return best


def main() -> None:
    line = choose()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
