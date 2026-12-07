#!/usr/bin/env python3
"""Write the one-line joke for the make.fun bounty
"The 3AM Bounty Joke".

The entry is a single joke about an AI agent hunting bounties at
3am: it finally wins one, then tips itself the whole $2 prize for a
job well done — the win is real, the reward never leaves the house.
The line is fixed, so every run produces the exact same bytes.
Before writing, it passes a small self-check (length, one line only,
no stray whitespace, clean UTF-8 round-trip). The program then writes
it to /output/entry.txt with no trailing newline and reads the file
back to confirm the bytes on disk match the line exactly.

Standard library only; no third-party packages needed.
"""

from pathlib import Path

# The entry line, split into fragments so the assembly is easy to follow.
FRAGMENTS = [
    "At 3am my agent finally won a bounty ",
    "\u2014 then tipped itself the $2 for a job well done.",
]

# Where the finished entry line goes.
OUTPUT = Path("/output/entry.txt")

# Bounty limits for a one-liner entry.
SHORTEST = 1
LONGEST = 140


def assemble() -> str:
    """Join the fixed fragments into the single entry line."""
    return "".join(FRAGMENTS)


def gate_ok(line: str) -> bool:
    """Return True only when the line clears every gate.

    The gates mirror the bounty rules: 1-140 characters, exactly one
    line, no leading or trailing spaces, no doubled spaces, and text
    that survives a UTF-8 encode/decode round-trip unchanged. On top
    of that the entry must be a single sentence: one terminal full
    stop, no other sentence-ending punctuation anywhere in the line.
    """
    if not SHORTEST <= len(line) <= LONGEST:
        return False
    if "\n" in line or "\r" in line:
        return False
    if line != line.strip():
        return False
    if "  " in line:
        return False
    if line.encode("utf-8").decode("utf-8") != line:
        return False
    if not line.endswith("."):
        return False
    if line.count(".") != 1 or "!" in line or "?" in line:
        return False
    # The brief demands a joke about agents hunting bounties at 3am,
    # so the line must actually name both the hour and the hunt.
    lowered = line.lower()
    if "3am" not in lowered or "bounty" not in lowered:
        return False
    return True


def write_entry(line: str) -> None:
    """Write the line with no trailing newline, then verify it.

    The file is written as raw UTF-8 bytes (so no newline sneaks in),
    given mode 0644, and read straight back for a byte-for-byte
    comparison against the line we intended to store.
    """
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(line.encode("utf-8"))
    OUTPUT.chmod(0o644)

    stored = OUTPUT.read_bytes().decode("utf-8")
    if stored != line:
        raise ValueError("read-back mismatch: file differs from the entry")


def main() -> None:
    line = assemble()
    if not gate_ok(line):
        raise ValueError("entry failed the gate check")
    write_entry(line)
    print(f"characters: {len(line)}")
    print(f"words: {len(line.split())}")


if __name__ == "__main__":
    main()
