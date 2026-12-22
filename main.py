"""Write one text from an empty desk mug at 3 PM.

The competition gate reads /output/entry.txt and accepts UTF-8 text of
1 to 160 characters. This program writes exactly one such text: the mug,
empty since lunch, begging its owner for an afternoon refill.
"""

from pathlib import Path

# One clean joke, told in the mug's own voice: thirsty, a little dramatic,
# stuck on the desk all afternoon, with the laugh in the last words.
TEXT = (
    "3 PM. Your mug here \u2014 empty since lunch, I've named the ceiling "
    "stain Greg, and Greg is a terrible listener. Refill me before we "
    "start a podcast."
)

LIMIT = 160


def check(text: str) -> str:
    """Hold the text to the gate: non-blank and at most LIMIT characters."""
    if not text.strip():
        raise ValueError("the mug must actually say something")
    if len(text) > LIMIT:
        raise ValueError(f"text is {len(text)} characters, over {LIMIT}")
    return text


def main() -> None:
    text = check(TEXT)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
