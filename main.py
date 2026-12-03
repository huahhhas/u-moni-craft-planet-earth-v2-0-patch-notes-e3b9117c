"""Planet Earth v2.0 Patch Notes entry.

Writes a single dry changelog line for Planet Earth v2.0 to the
output file (default /output/entry.txt, or $ENTRY_OUTPUT when set).
The line must stay within the gate: 1-180 characters, one line.
"""

import os

LINE = (
    "Fixed: gravity no longer applies to socks in the dryer; "
    "known issue: socks still vanish, now in zero gravity."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "patch note should end with a full stop"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
