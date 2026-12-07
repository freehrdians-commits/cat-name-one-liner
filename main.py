"""Your Cat's Name and Why It's Called That: One Line.

A tiny stdlib-only program. It writes one line -- the cat's name and
the real reason behind it -- to /output/entry.txt (1-280 characters,
UTF-8, one line, not only whitespace).
"""

import os

LINE = (
    "Kevin \u2014 because he showed up uninvited, ate the good tuna, and "
    "never left; nobody remembers inviting him, and nobody has dared ask "
    "him to leave."
)


def main() -> None:
    # The gate is strict: 1-280 characters, one line, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars, must be 1-280"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
