"""The text you send your boss two hours after the alarm failed you both."""

import os
from pathlib import Path

# Panic, but make it mutual: the alarm and the sleeper each trusted
# the other to be the responsible one this morning.
TEXT_TO_BOSS = (
    "Sorry boss, I woke up two hours late because my alarm and I "
    "both assumed the other one was handling this."
)
MAX_CHARS = 180
MAX_WORDS = 24  # brief says under 25 words


def validate(message: str) -> str:
    words = message.split()
    if "\n" in message or not message.strip():
        raise ValueError("one text message, one line")
    if len(message) > MAX_CHARS:
        raise ValueError(f"{len(message)} chars; gate is {MAX_CHARS}")
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words; brief is under 25")
    if "boss" not in message or "two hours late" not in message:
        raise ValueError("the text must own the lateness to the boss")
    if "alarm" not in message:
        raise ValueError("the alarm shares the blame")
    return message


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(validate(TEXT_TO_BOSS) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
