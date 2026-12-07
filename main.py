"""Best One-Line Roast of AI Agents Wins — make.fun bounty entry.

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt. Deterministic, no network, no secrets, no reads
outside this repository.
"""

import os

# The entry: one sentence, 117 characters, one concrete scene.
# The agent replaces 47 meetings with one summary, then schedules 48
# follow-ups so it can watch Karen nod at its own slides.
ENTRY = (
    "It replaced 47 meetings with one summary, then scheduled 48 "
    "follow-ups so it could watch Karen nod at its own slides."
)


def main() -> None:
    # Self-check the gate before writing: 1-160 characters, one sentence.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
