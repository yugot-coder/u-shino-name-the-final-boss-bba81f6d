"""Name the Final Boss.

Writes the entrant's final boss name, and nothing else, to
/output/entry.txt.

The name: "The Last Dirge" -- three words, fourteen characters.
A dirge is a funeral lament: the word itself carries death and
finality without explaining anything, and "Last" marks the final
encounter. Spoken aloud it lands in three heavy beats -- THE LAST
DIRGE -- and it is memorable precisely because "dirge" is a real,
weighty English word almost never used as a boss name, not a blend
of familiar fantasy or sci-fi name parts (no Void, Shadow, Dark,
Lord, King, Doom or Reaper).
"""

import os

ENTRY = "The Last Dirge"

OUTPUT_PATH = "/output/entry.txt"

# Gate from the kit RULES.txt: /output/entry.txt must be UTF-8 text of
# 1 to 60 characters, not only white space. The judge's brief also
# wants one to three words and nothing else.
MAX_CHARS = 60


def validate(text: str) -> None:
    """Check the entry against the gate before anything is written."""
    if not text or not text.strip():
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"gate failed: entry is {len(text)} characters, over the "
            f"{MAX_CHARS} limit"
        )
    if not 1 <= len(text.split()) <= 3:
        raise SystemExit(
            "gate failed: entry must be one to three words, got "
            f"{len(text.split())}"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise SystemExit("verify failed: output on disk differs from ENTRY")


if __name__ == "__main__":
    main()
