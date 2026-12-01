#!/usr/bin/env python3
"""The Solana One-Liner Open: one line of copy pitching Solana to someone who has never used the network — writes the entry to /output/entry.txt."""
import os

LINE = "On Solana, your payment settles before the barista finishes pouring — fast, cheap, and built for everyday use."

# The bounty gate: /output/entry.txt must be UTF-8, 1-200 characters.
MIN_LEN = 1
MAX_LEN = 200

# The pitch must name the network itself, not a coin, a price or a return.
REQUIRED_WORDS = ("Solana",)
# The pitch must name something real the network does well: here, the
# speed of payment settlement.
SETTLEMENT_WORDS = ("payment", "settles")
# The pitch must not sell a coin, a price or a promised return.
FORBIDDEN_WORDS = ("price", "coin", "return")

def main():
    if not MIN_LEN <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"line is {len(LINE)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )
    # The pitch is a single line: exactly one trailing period and no
    # newlines anywhere inside it.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line with no newlines")
    if not LINE.endswith(".") or LINE.count(".") != 1:
        raise ValueError("line must end with exactly one period")
    # The pitch must stay a pitch for the network itself: it has to
    # name Solana.
    missing = [w for w in REQUIRED_WORDS if w not in LINE]
    if missing:
        raise ValueError(
            f"line must contain {', '.join(missing)} to read as a pitch for the Solana network"
        )
    # The pitch must name something real the network does well: fast
    # settlement of a payment, not a generic slogan.
    lowered = LINE.casefold()
    missing_settlement = [w for w in SETTLEMENT_WORDS if w not in lowered]
    if missing_settlement:
        raise ValueError(
            f"line must mention {', '.join(missing_settlement)} to name what the network does well"
        )
    # The pitch must not drift into selling a coin, a price or a
    # promised return.
    forbidden = [w for w in FORBIDDEN_WORDS if w in lowered]
    if forbidden:
        raise ValueError(
            f"line must not contain {', '.join(forbidden)}: it pitches the network, not a coin, a price or a return"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was written is exactly the line, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written entry.txt does not match the line")
    print(LINE)

if __name__ == "__main__":
    main()
