"""Write the chosen two-line image prompt as exact UTF-8 bytes."""

import os
from pathlib import Path


PROMPT = (
    "35mm photo of [SUBJECT] through an old window, grey daylight, "
    "yellowed tape across one cracked pane"
)
FORCED_DETAIL = "yellowed tape on the cracked pane"
DETAIL_OBJECT = "yellowed tape"
MAX_CHARACTERS = 140
GENERIC_QUALITY_WORDS = (
    "beautiful", "stunning", "realistic", "highly detailed", "8k", "masterpiece"
)


def entry_text() -> str:
    return "\n".join((PROMPT, FORCED_DETAIL))


def validate_entry(text: str) -> None:
    lines = text.split("\n")
    if len(lines) != 2 or any(not line.strip() for line in lines) or "\r" in text:
        raise SystemExit("Invalid entry: expected exactly two nonempty LF-separated lines.")
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise SystemExit(
            f"Invalid entry: expected 1 to {MAX_CHARACTERS} characters; got {len(text)}."
        )
    if "[SUBJECT]" not in lines[0]:
        raise SystemExit("Invalid entry: first line must contain [SUBJECT].")
    if any(DETAIL_OBJECT not in line.casefold() for line in lines):
        raise SystemExit("Invalid entry: both lines must name yellowed tape.")
    for word in GENERIC_QUALITY_WORDS:
        if word in text.casefold():
            raise SystemExit(f"Invalid entry: generic quality word is forbidden: {word}.")


def main() -> None:
    text = entry_text()
    validate_entry(text)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
