"""One Sentence to Grow AgentQuest entry.

Writes one original growth sentence — the best idea for more badge mints
and more daily check-ins — to /output/entry.txt (falling back to
./entry.txt if /output cannot be created).

The idea: turn the daily check-in itself into a streak badge that grows
rarer every 7 days and unlocks a rare mint at a 30-day streak. It is a
change to the badge and check-in flow the product already has, and the
cause holds up: a missed day visibly costs a level (loss aversion brings
people back daily), and the rare mint at day 30 gives every check-in a
badge to earn, so check-ins and mints grow together instead of separately.

Pure Python standard library only.
"""

LINE = (
    "Turn every daily check-in into a streak badge that grows rarer every 7 days "
    "and unlocks a rare mint at 30 days, so a missed day visibly costs a level "
    "and coming back feels like catching up, not starting over."
)


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line or line.isspace():
        raise ValueError("LINE must not be empty or only whitespace")
    if len(line) > 240:
        raise ValueError(f"LINE is {len(line)} chars, over the 240-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-240 chars, no trailing newline)"
        )


def main() -> None:
    validate(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the validated
    # line: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
