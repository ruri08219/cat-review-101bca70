#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

Writes the single line of the review the cat would write about its human's
life choices to /output/entry.txt.

The line (144 characters, one line, UTF-8):
  His dating profile says 'cat person.' He locked me out of the bedroom on
  date night, then texted her I was 'shy.' I am not shy. I am the review.

Why this line: one scene (date night), one specific detail (he texted her the
cat was "shy"), one turn — the cat is not shy, the cat IS the review. The
cat's own logic throughout: the human claims to be a "cat person" on his
dating profile, then locks the cat out to impress a date. No modal cat joke
(no bed the cat never uses, no sleeping on the keyboard, no sunbeam); the
punchline lands on the last words and is quotable.
"""

import os

ENTRY = (
    "His dating profile says 'cat person.' He locked me out of the bedroom "
    "on date night, then texted her I was 'shy.' I am not shy. "
    "I am the review."
)


def main() -> None:
    # Self-check against the sealed gate before writing: UTF-8 text of 1 to
    # 199 characters, one line, not only white space. Fail loudly rather than
    # shipping an entry the gate would refuse.
    if not (1 <= len(ENTRY) <= 199):
        raise SystemExit("entry fails the gate: must be 1-199 characters")
    if "\n" in ENTRY or not ENTRY.strip():
        raise SystemExit("entry fails the gate: one non-blank line")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    # Round-trip: the file the gate reads must be exactly the line above.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise SystemExit("entry failed round-trip verification")


if __name__ == "__main__":
    main()
