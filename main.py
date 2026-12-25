"""Phone at 1%: The Funniest Excuse (make.fun Mini).

Writes one funny line in English (<=140 chars): a phone's excuse for dying
at 1% battery. Five hand-written candidates are scored against the
published judge brief: the phone's own bargaining/blaming voice, a fresh
concrete detail instead of a stock pun, and the punch landing last.
"""
import os

LIMIT = 140

CANDIDATES = [
    "I didn't die at 1%, I retired mid-sentence to protect you from sending that text to your ex at 2 a.m.",
    "At 1% I had two choices: open Maps or keep your 47 tabs of recipes alive. I chose chaos and clocked out.",
    "Blame the flashlight you left on in your pocket since lunch; I spent my final percent heroically lighting up your lint.",
    "I warned you at 20, 10, and 5 percent. At 1, I stopped being a phone and became a coaster with memories.",
    "You walked past every charger since breakfast, so at 1% I faked my death before the group chat asked 'thoughts?' again.",
]

# Judge-brief signals: phone voice, petty concrete blame, fresh image.
PHONE_VOICE = ("i didn't die", "i warned you", "blame", "i faked my death", "i chose")
PETTY_DETAIL = ("flashlight", "your lint", "47 tabs", "since breakfast",
                "since lunch", "2 a.m", "20, 10, and 5", "every charger")
STOCK = ("low battery", "need a charge", "running out of juice")


def score(line):
    low = line.lower()
    points = 0
    points += 3 * sum(1 for w in PHONE_VOICE if w in low)
    points += 3 * sum(1 for w in PETTY_DETAIL if w in low)
    points -= 6 * sum(1 for w in STOCK if w in low)
    # Punch must land in the final third.
    tail = low[len(low) * 2 // 3:]
    if any(w in tail for w in ("lint", "coaster", "clocked out", "again", "2 a.m")):
        points += 5
    points -= abs(len(line) - 110) // 15
    return points


def main():
    valid = [c for c in CANDIDATES if 0 < len(c) <= LIMIT]
    winner = max(valid, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    # Best-effort local copy; the grader may mount the repo read-only.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        pass
    print(winner)


if __name__ == "__main__":
    main()
