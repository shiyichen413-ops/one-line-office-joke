"""One-Line Office Joke Laugh-Off — make.fun entry.

Running this program writes the entry to /output/entry.txt:
one original line about office life, no more than 200 characters.
"""

from pathlib import Path

ENTRY_TEXT = "My manager moved the deadline closer to motivate us — now the deadline, my sleep, and I are all in a group chat called Panic."

OUTPUT_PATH = Path("/output/entry.txt")


def emit_entry() -> None:
    """Write the single joke to the output file as UTF-8."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
