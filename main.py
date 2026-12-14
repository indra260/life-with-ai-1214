"""One line about daily life with an AI assistant.

The joke lives on the assistant's endless encouragement: every small
domestic failure gets rebranded as a virtue, until the praise itself
becomes the punchline.
"""

import os
from pathlib import Path

LINE = (
    'My assistant called my 3 a.m. idea "brilliant," my typo "creative," '
    'and my burnt toast "rustic"\u2014we\'re in a very supportive lie.'
)


def output_path() -> Path:
    """Return the grader's output path.

    ENTRY_OUTPUT only exists so local test runs can write somewhere
    private; the grader sets nothing and gets /output/entry.txt.
    """
    path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    # The gate accepts 1 to 140 characters; fail loudly rather than
    # silently shipping an entry the judge will never see.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} characters, cap is 140")
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
