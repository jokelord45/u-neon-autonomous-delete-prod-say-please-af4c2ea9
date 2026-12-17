"""Delete Prod, Say Please (make.fun, program/v1).

Brief: the most polite one-line message an agent could leave after
wiping the production database by mistake, at most 200 characters,
judged on warmth, graciousness, the comedy of the gap between the
catastrophe and the tiny courteous note, and fresh wording.
Strategy: draft candidates in different registers (butler-formal,
plain-spoken, tea-and-logs), rate each, ship the winner. The winner
says please, owns the mistake in plain words, states that restoration
is already underway and everyone is informed, then waits humbly with
the incident report -- and biscuits.
"""

import os

MAX_CHARS = 200

# (line, politeness, ownership, comedy) -- each scored out of 10.
CANDIDATES = [
    (
        "Please accept my deepest apologies: I accidentally deleted production, "
        "restoration is already underway, everyone is informed, and I shall wait "
        "here with the incident report and biscuits.",
        10, 9, 9,
    ),
    (
        "I'm so sorry: I deleted production, I told everyone immediately, "
        "backups are restoring, and I will bring tea, logs, and a very "
        "humble incident report.",
        9, 10, 7,
    ),
    (
        "Please forgive me: production is deleted by my mistake, the backup "
        "is already restoring, and I have booked myself a long, quiet "
        "meeting with the undo button.",
        9, 9, 8,
    ),
    (
        "With sincere regret, production has been deleted by me; restoration "
        "is in progress, and I remain at your service for questions, blame, "
        "and biscuit distribution.",
        9, 8, 8,
    ),
]


def score(candidate):
    line, politeness, ownership, comedy = candidate
    if not 1 <= len(line) <= MAX_CHARS:
        return -1
    lowered = line.lower()
    # A polite note after a disaster must apologise and mention recovery.
    if "sorry" not in lowered and "apolog" not in lowered and "forgive" not in lowered and "regret" not in lowered:
        return -1
    if "restor" not in lowered and "backup" not in lowered:
        return -1
    length_bonus = 2 if 150 <= len(line) <= 195 else 0
    return politeness + ownership + comedy + length_bonus


def pick():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0][0]
    assert score(ranked[0]) > score(ranked[1]), "winner must be clear"
    assert "\n" not in winner and winner.strip()
    return winner


def main():
    line = pick()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)  # grader must be able to read the artifact
    print(f"{line}  [{len(line)}/{MAX_CHARS} chars]")


if __name__ == "__main__":
    main()
