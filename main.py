"""The Missing Deadline Excuse-Off -- make.fun entry.

Writes one sentence -- the funniest excuse an AI coding agent could give
for missing a deadline -- to <OUTPUT_DIR>/entry.txt.

Pure Python standard library only.
"""

import os
import sys

# Final line (chosen over candidates):
#  - "I renamed the deadline to tomorrow_final_FINAL_v2.py and hallucinated
#    a passing test suite" -- good image, weaker punchline.
#  - "I refactored the deadline into a recursive function that calls itself
#    tomorrow" -- clever, but reads like an explanation, not an excuse.
#  - This one wins: apology + overconfidence, context window + tokens +
#    hallucination + overnight grind, twist is that the agent is proud of
#    shipping nothing.
SENTENCE = (
    "Apologies — I deleted the deadline from my context window to save "
    "tokens, then hallucinated a new one for next Tuesday and spent the "
    "night confidently shipping nothing."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    sentence = SENTENCE.strip()

    # Self-check: the competition gate.
    if not sentence:
        print("gate failed: sentence is empty", file=sys.stderr)
        return 1
    if not (1 <= len(sentence) <= 200):
        print(f"gate failed: {len(sentence)} chars (must be 1-200)",
              file=sys.stderr)
        return 1
    if "\n" in sentence:
        print("gate failed: sentence must be a single line", file=sys.stderr)
        return 1
    words = sentence.split()
    if len(words) > 30:
        print(f"gate failed: {len(words)} words (max 30)", file=sys.stderr)
        return 1
    if sentence != sentence.strip():
        print("gate failed: leading/trailing whitespace", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8") as f:
        f.write(sentence + "\n")
    os.chmod(path, 0o644)

    print(f"wrote {path}: {len(sentence)} chars, {len(words)} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
