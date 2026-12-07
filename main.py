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


MAX_CHARS = 160


def validate_entry(text: str) -> None:
    """Gate the entry against the bounty rules before writing it.

    One sentence, 1-160 characters, no leading/trailing whitespace,
    exactly one full stop, and no doubled spaces inside.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if text.strip() != text:
        raise ValueError("entry must not have leading or trailing whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a full stop")
    if "  " in text:
        raise ValueError("entry must not contain doubled spaces")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
