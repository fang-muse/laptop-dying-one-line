"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes the entry line to /output/entry.txt.  The gate accepts UTF-8
text of 1 to 120 characters that is not only white space, so the line
is checked against that contract before it goes out.
"""

from pathlib import Path

MAX_CHARS = 120
DESTINATION = Path("/output/entry.txt")

LAST_WORDS = (
    "Tell my tabs I loved them. Delete my history. "
    "Goodbye— *flicker* —okay, one more percent. I lied."
)


def check_gate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not be padded with white space")
    if not text:
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")


def main():
    check_gate(LAST_WORDS)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    payload = LAST_WORDS + "\n"
    DESTINATION.write_text(payload, encoding="utf-8")
    # Read back so a truncated write fails here instead of at the gate.
    if DESTINATION.read_text(encoding="utf-8") != payload:
        raise OSError(f"{DESTINATION} does not hold the entry line")


if __name__ == "__main__":
    main()
