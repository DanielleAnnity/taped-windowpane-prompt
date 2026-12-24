"""Write the chosen two-line image prompt as exact UTF-8 bytes."""

import os
from pathlib import Path


PROMPT = (
    "35mm photo of [SUBJECT] through an old window, grey daylight, "
    "yellowed tape across one cracked pane"
)
FORCED_DETAIL = "yellowed tape on the cracked pane"


def entry_text() -> str:
    return "\n".join((PROMPT, FORCED_DETAIL))


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
