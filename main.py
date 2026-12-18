"""Entry for the make.fun JSON Cleanup Sprint.

Writes /output/entry.txt containing the source code of a Node.js 22
program that reads a JSON array of objects from stdin, keeps the first
record for each id, sorts the survivors by ascending numeric id, and
writes the resulting JSON array to stdout with every field preserved.
Pure Python standard library only.
"""

import os
import sys

# The judged text: a complete Node.js 22 program, standard library only.
NODE_PROGRAM = """\
// JSON cleanup: keep the first record per id, sort by ascending id.
const fs = require("node:fs");

// Read all of stdin, then parse the JSON array of records.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index the first record seen for each id; later
// duplicates (even with different data) are dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric sort: comparing ids directly (not subtracting) keeps the
// order exact for negative and large safe-integer ids alike.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

// Exactly the resulting JSON array, nothing else.
process.stdout.write(JSON.stringify(cleaned));
"""


def validate_entry_text(text: str) -> None:
    """Hold the entry text to the competition gate before writing it."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry text must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    text.encode("utf-8")  # must be encodable as UTF-8
    if not text.endswith("\n"):
        raise ValueError("entry text should end with a newline")


def main() -> int:
    text = NODE_PROGRAM
    validate_entry_text(text)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    # Round-trip check: what landed on disk must match exactly.
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise RuntimeError("entry.txt round-trip mismatch")

    print(f"wrote {entry_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
