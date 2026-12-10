"""One-line joke about robots taking over everyday life.

Writes a single-line joke to /output/entry.txt (gate: 1-240 UTF-8 chars,
single line, not only whitespace).
"""

# The joke, built from named parts so the setup and the twist stay distinct.
SETUP = "My robot vacuum unionized the toaster"
TWIST = "filed a formal complaint about my crumbs"
PAYOFF = "and now the house cleans itself while I am the one on probation"

LINE = f"{SETUP}, {TWIST}, {PAYOFF}."

# Gate: 1 to 240 characters, single line.
assert 1 <= len(LINE) <= 240, f"entry is {len(LINE)} chars, outside the 1-240 gate"
assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
