"""Fridge at midnight entry: one line to /output/entry.txt."""
from pathlib import Path

ENTRY = "It's 12:03 a.m., you're in socks staring at 3-day-old rice like it owes you money, and I'm the only witness who won't tell your diet app."

# 137 chars; the bounty allows at most 280 characters, one line only.
def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
