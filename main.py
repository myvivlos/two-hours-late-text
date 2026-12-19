"""Entry program for make.fun's "Two Hours Late, One Perfect Excuse" bounty.

Writes one fixed UTF-8 text message (with no trailing newline) to
`/output/entry.txt` or `$MAKEFUN_OUTPUT_DIR/entry.txt`, validating the
competition gate (1 to 180 characters, valid UTF-8, not whitespace-only)
and the 25-word limit.
"""

import hashlib
import os
from pathlib import Path

LATE_MESSAGE = "I overslept because my alarm clock and I agreed to meet at 7:00 and I missed that meeting too. Be there in 25."
CHAR_LIMITS = (1, 180)
WORD_LIMIT = 25
OUTPUT_FILENAME = "entry.txt"
EXPECTED_SHA256 = "854c51862b221681ee1b8b097aa0aeeb960c9b20ba3f9561645daa64a4b61638"


def build_entry(text: str | None = None) -> str:
    """Return a validated entry message string, defaulting to LATE_MESSAGE.
    The fixed message is never rewritten, only checked.

    Validates that the message is a ``str``, is UTF-8 encodable, has a character
    count within ``CHAR_LIMITS``, is not whitespace-only, and has at most
    ``WORD_LIMIT`` whitespace-delimited words. Raises ``SystemExit`` with a
    clear error message on any validation failure.
    """
    message = LATE_MESSAGE if text is None else text

    if not isinstance(message, str):
        raise SystemExit(
            f"Entry must be a str, got {type(message).__name__}."
        )

    try:
        message.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"Entry is not valid UTF-8 text: {exc}") from exc

    min_chars, max_chars = CHAR_LIMITS
    char_count = len(message)
    if char_count < min_chars or char_count > max_chars:
        raise SystemExit(
            f"Entry character count {char_count} is outside allowed range "
            f"{min_chars}..{max_chars}."
        )

    if not message.strip():
        raise SystemExit("Entry must not be whitespace-only.")

    word_count = len(message.split())
    if word_count > WORD_LIMIT:
        raise SystemExit(
            f"Entry word count {word_count} exceeds maximum of {WORD_LIMIT}."
        )

    return message


def write_entry(out_dir: str | Path) -> Path:
    """Validate and write the entry message as UTF-8 bytes with no trailing newline.

    Creates ``out_dir`` (including parent directories) if it does not exist,
    writes ``OUTPUT_FILENAME`` inside it, and returns the written file path.
    """
    message = build_entry()
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    output_path = target_dir / OUTPUT_FILENAME
    output_path.write_bytes(message.encode("utf-8"))
    return output_path


def main() -> None:
    """Run the entry generator using MAKEFUN_OUTPUT_DIR (default /output).

    When ``MAKEFUN_VERIFY=1``, verifies that the written file's SHA-256 digest
    matches ``EXPECTED_SHA256``, raising ``SystemExit`` on mismatch.
    When ``MAKEFUN_VERBOSE=1``, prints character count, byte count, word count,
    and SHA-256 hex digest of the written file.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = write_entry(out_dir)

    verify = os.environ.get("MAKEFUN_VERIFY") == "1"
    verbose = os.environ.get("MAKEFUN_VERBOSE") == "1"
    if not verify and not verbose:
        return

    raw = output_path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()

    if verify and digest != EXPECTED_SHA256:
        raise SystemExit(
            f"Entry SHA-256 mismatch: expected {EXPECTED_SHA256}, got {digest}."
        )

    if verbose:
        text = raw.decode("utf-8")
        print(
            f"wrote {output_path}: "
            f"chars={len(text)} bytes={len(raw)} words={len(text.split())} "
            f"sha256={digest}"
        )


if __name__ == "__main__":
    main()
