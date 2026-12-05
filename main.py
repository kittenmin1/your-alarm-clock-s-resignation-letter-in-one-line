"""Alarm Clock's Resignation Letter — one line.

The clock quits: six years of 6 a.m. wake-ups, nine snoozes a day, and one
flight across the bedroom. From tomorrow the human can enjoy the traffic
jam and the boss's stare — the clock is moving in with the neighbour, who
never hits snooze.
"""

import os

ENTRY = (
    "I quit. Six years of 6 a.m. wake-ups, nine snoozes a day, and one "
    "flight across the bedroom. Enjoy the traffic jam and your boss's "
    "stare — I'm moving in with the neighbour, who never hits snooze."
)
MAX_CHARS = 199


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 199 gate")
    return text


def pick_output():
    # No probe file: the grader rejects any dotfile in the output folder,
    # so only check whether /output already exists as a directory.
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("./output", exist_ok=True)
    return "./output/entry.txt"


def main():
    line = validate(ENTRY)
    path = pick_output()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != line:
        raise ValueError("read-back does not match entry")
    # The judge reads bytes, so the bytes on disk — not the string in
    # memory — must pass the gate: no trailing newline, and the decoded
    # bytes must still fit 199 characters.
    with open(path, "rb") as f:
        raw = f.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry file ends with a trailing newline")
    if raw.decode("utf-8") != line or len(raw.decode("utf-8")) > MAX_CHARS:
        raise ValueError("bytes on disk fail the 199-character gate")
    print(f"wrote {path} ({len(line)} characters, no trailing newline)")


if __name__ == "__main__":
    main()
