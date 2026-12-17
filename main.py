"""Write one self-incriminating bug-report subject line."""

import os


def subject_line():
    """Return the single line judged for this entry.

    The reporter caused the loss and still sounds surprised,
    so the blunder lands in the final few words.
    """
    line = (
        "App deleted all 4,000 of my photos after I tapped "
        "'Delete all photos' just to see if it was serious"
    )
    if not 1 <= len(line) <= 200:
        raise ValueError("subject line must be 1 to 200 characters")
    if "\n" in line:
        raise ValueError("subject line must be a single line")
    return line


def main():
    """Write the subject line to the grader's output path."""
    line = subject_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
