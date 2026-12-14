"""Share one honest line about perfectly remembered reminders."""

import os

LINE = "My AI assistant remembers everything, so now I don't forget things — I just ignore reminders in a much more informed way."
MAX_CHARS = 140


def confirm_shape(reminder: str) -> None:
    """Make sure the joke fits its frame before it goes out."""
    if not 1 <= len(reminder) <= MAX_CHARS:
        raise ValueError(f"line must span 1..{MAX_CHARS} characters")
    if "\n" in reminder or "\r" in reminder:
        raise ValueError("line must remain exactly one line")
    if reminder != reminder.strip():
        raise ValueError("line must not wear whitespace at its edges")


def main() -> None:
    confirm_shape(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as sink:
        echoed = sink.read()
    if echoed != LINE:
        raise RuntimeError("stored line differs from LINE")
    print(LINE)


if __name__ == "__main__":
    main()
