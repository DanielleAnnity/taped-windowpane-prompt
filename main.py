"""A reusable image prompt on line one, the single detail it forces on line two.

Any subject can stand behind a window, so the window carries the detail.
"""

import os
from pathlib import Path

PROMPT = "35mm photo of [SUBJECT] through an old window, grey daylight, yellowed tape across one cracked pane"
DETAIL = "yellowed tape on the cracked pane"


EMPTY_WORDS = {"beautiful", "stunning", "realistic", "detailed", "masterpiece", "8k", "perfect"}


def main() -> None:
    entry = f"{PROMPT}\n{DETAIL}"
    if len(entry) > 140:
        raise SystemExit(f"both lines together are {len(entry)} characters, the gate takes 140")
    if EMPTY_WORDS & set(PROMPT.lower().replace(",", "").split()):
        raise SystemExit("the prompt leans on a quality word instead of a thing")
    if "[SUBJECT]" not in PROMPT or "yellowed tape" not in PROMPT:
        raise SystemExit("the prompt needs its slot and its forced detail")
    where = Path(os.environ.get("OUTPUT_DIR", "/output"))
    where.mkdir(parents=True, exist_ok=True)
    (where / "entry.txt").write_bytes(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
