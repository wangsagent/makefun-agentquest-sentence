"""Write one sentence proposing a way to grow AgentQuest.

The idea closes a two-way loop between the two metrics that matter:
daily check-ins earn progress toward a badge mint, and that mint in
turn protects the check-in streak, so each action motivates the next.
"""

import os
import sys

SENTENCE = (
    "Give every daily check-in 1 of 7 shards toward a mintable weekly "
    "badge, and make minting it grant a streak-freeze, so check-ins "
    "earn the mint and the mint protects tomorrow's check-in."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 240


def validate(text):
    """Return a list of problems with the entry text (empty if valid)."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry is %d characters; must be %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text.strip():
        problems.append("entry must be a single line")
    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")
    # One sentence: exactly one sentence-ending mark, at the very end.
    body = text.strip()
    endings = [ch for ch in body if ch in ".!?"]
    if len(endings) != 1 or body[-1] not in ".!?":
        problems.append("entry must be exactly one sentence")
    return problems


def main():
    problems = validate(SENTENCE)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    print("wrote %d characters to %s" % (len(SENTENCE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
