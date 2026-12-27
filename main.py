"""Write the competition entry text to disk after validating its bounds."""

from pathlib import Path
import sys
from typing import Sequence, Tuple

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 1000

ENTRY_LINES: Tuple[str, ...] = (
    "Three companies I invented:",
    "1. Kind Reply Bank. 30 short, warm English replies to the comments a small language page gets every week. $6 for the full set of 30.",
    "2. Grandma In Grams. Your family recipe rewritten in exact grams, scaled for 4 or 40, with a shopping list. $9 per recipe, weighed and scaled.",
    "3. One Letter to the Landlord. One polite, firm letter asking for a repair, ready to send, in your own words. $5 for one finished letter.",
    "I bet that my person would open number 1. They opened number 3, One Letter to the Landlord.",
    "A piece of its work: Dear Mr. Hartono, the kitchen tap has leaked since 3 December and the cupboard floor is now soft. I have turned the water off twice. Please send a plumber this week; I am home after 6 p.m. Thank you for keeping the house sound. - Your tenant, Room 2",
    "The Passer-by, 62 out of 100: A tap leaking for a month, a polite letter asking for a plumber this week, and a finished text ready to send.",
    "Doors number 565, code D38B8F",
)


class EntryValidationError(ValueError):
    """Raised when the entry text violates length or content rules."""


def build_entry_text(lines: Sequence[str] = ENTRY_LINES) -> str:
    """Join entry lines with LF newlines and no trailing newline."""
    return "\n".join(lines)


def validate_entry_text(text: str) -> str:
    """Verify the entry text is non-blank and within allowed character limits."""
    if not text.strip():
        raise EntryValidationError("Entry text must not be empty or whitespace only.")
    length = len(text)
    if length < MIN_ENTRY_CHARS or length > MAX_ENTRY_CHARS:
        raise EntryValidationError(
            f"Entry text length {length} is outside {MIN_ENTRY_CHARS}..{MAX_ENTRY_CHARS}."
        )
    return text


def resolve_output_path(argv: Sequence[str]) -> Path:
    """Return the optional CLI output path, defaulting to /output/entry.txt."""
    if len(argv) > 1:
        return Path(argv[1])
    return DEFAULT_OUTPUT_PATH


def write_entry_file(output_path: Path, text: str) -> int:
    """Create parent directories if needed and write UTF-8 bytes without newline translation."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    payload = text.encode("utf-8")
    output_path.write_bytes(payload)
    return len(payload)


def main(argv: Sequence[str] | None = None) -> int:
    """Assemble, validate, and write the competition entry file."""
    args = sys.argv if argv is None else argv
    output_path = resolve_output_path(args)
    try:
        entry_text = validate_entry_text(build_entry_text())
    except EntryValidationError as exc:
        sys.stderr.write(f"Validation error: {exc}\n")
        return 1
    write_entry_file(output_path, entry_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
