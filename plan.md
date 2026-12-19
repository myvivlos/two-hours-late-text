# Implementation Plan — `entry-late` (`u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3`)

This plan specifies the complete execution phase for building the make.fun bounty entry inside `/home/mika/workspace/vivlos/misc/makefun/entry-late`. Follow every step verbatim with no guesswork.

---

## 1. Goal and Judging Criteria

### Goal

Build a self-contained Python 3 entry program (`main.py`) in `/home/mika/workspace/vivlos/misc/makefun/entry-late` for the make.fun bounty **Two Hours Late, One Perfect Excuse** (`u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3`).

The grader executes the entry in a network-isolated Python 3.13 sandbox (`1 CPU`, `512 MB RAM`, `64 PIDs`, `60 s` wall budget, no environment secrets) using:

```sh
python3 -P -s /bot/main.py
```

The program must write one fixed, validated UTF-8 text message (with **no trailing newline**) to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set).

### Fixed Entry Message (Immutable — Byte for Byte)

Use this exact string verbatim. Never rewrite, reword, repunctuate, trim, or extend it:

```text
I overslept because my alarm clock and I agreed to meet at 7:00 and I missed that meeting too. Be there in 25.
```

Verified invariants:

| Property | Exact Expected Value |
| --- | --- |
| Characters | `110` |
| UTF-8 bytes | `110` |
| Words (whitespace-delimited) | `23` |
| Ends with | `in 25.` (no trailing `\n` or `\r`) |
| SHA-256 | `854c51862b221681ee1b8b097aa0aeeb960c9b20ba3f9561645daa64a4b61638` |

### Gate Specification (Quoted Verbatim from `RULES.txt`)

From `../late-kit/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3-kit/RULES.txt` (`## The gate`):

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 180 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### Judge Brief (Quoted Verbatim from `RULES.txt`)

From `../late-kit/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3-kit/RULES.txt` (`## The judge`):

> You are a comedy editor who reads workplace excuses all day. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open, where the funniest late-for-work text wins the reward pool.
>
> Each entry is a program that writes one short text message, the one a person sends their boss after waking up 2 hours late. You will be shown two text messages, Entry A and Entry B. Pick the funnier, more relatable and more original text message.
>
> Weigh them on these, most important first:
> 1. Read as a text message a worker sends their boss after waking up 2 hours late, so anything off that scenario, or addressed to someone else, loses to any text message on the subject.
> 2. Be the funniest: the excuse or detail is ridiculous in a way that lands as a joke.
> 3. Be relatable: anyone who has overslept would recognize the panic in it.
> 4. Be original: the excuse is fresh rather than a stock alarm-did-not-go-off line.
> 5. Sound believable enough to be a message a flustered person would really send.
>
> Length for its own sake does not count.
>
> Two text messages are almost never equally funny and relatable. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

---

## 2. Allowed and Forbidden Files

### Files Allowed to Touch (Execution Phase)

- `main.py` — create and refine at the repository root (`/home/mika/workspace/vivlos/misc/makefun/entry-late/main.py`).
- `plan.md` — already present at the repository root; commit in the first commit (do not alter unless strictly required).

### Files Strictly Forbidden to Touch

Do **not** create, edit, rename, chmod, or delete any of the following:

- `LICENSE`
- `README.md` (already contains the three live make.fun badges)
- `.gitignore` (already ignores `out/`)
- `.makefun/owner.json`
- `../late-kit/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3-kit/RULES.txt` (or any file inside `../late-kit/`)
- Anything outside `/home/mika/workspace/vivlos/misc/makefun/entry-late`

> Note: Running local verification with `MAKEFUN_OUTPUT_DIR=out` creates `out/entry.txt`. Because `out/` is listed in `.gitignore`, never stage or force-add `out/`.

---

## 3. Ordered Execution Steps

Work strictly inside `/home/mika/workspace/vivlos/misc/makefun/entry-late`.

### Step 1 — Confirm Clean Starting State

Verify the repository starts on commit `23ff093` with only `plan.md` untracked (and no modifications to forbidden files):

```sh
git status --short
git log --oneline -n 3
```

### Step 2 — Create `main.py` (Core Constants, Validation, and File Writer)

Create `/home/mika/workspace/vivlos/misc/makefun/entry-late/main.py` using **Python 3 standard library only** (`os`, `pathlib`, and `hashlib` added in Step 3 — no third-party packages and no sibling module imports so `python3 -P -s main.py` works identically to the grader).

Write the initial implementation containing:

- Constants:
  - `LATE_MESSAGE = "I overslept because my alarm clock and I agreed to meet at 7:00 and I missed that meeting too. Be there in 25."`
  - `CHAR_LIMITS = (1, 180)`
  - `WORD_LIMIT = 25`
  - `OUTPUT_FILENAME = "entry.txt"`
- `build_entry(text: str | None = None) -> str`:
  - Uses `message = LATE_MESSAGE if text is None else text` (never `text or LATE_MESSAGE`, because `""` must be rejected rather than replaced).
  - Checks `isinstance(message, str)`; otherwise raises `SystemExit` with a clear message.
  - Checks UTF-8 encodability with `message.encode("utf-8")`; on `UnicodeEncodeError`, raises `SystemExit` with a clear message.
  - Checks character count against `CHAR_LIMITS = (1, 180)`; if `< 1` or `> 180`, raises `SystemExit` with a clear message.
  - Checks `message.strip()`; if empty (whitespace-only), raises `SystemExit` with a clear message.
  - Checks word count `len(message.split()) <= WORD_LIMIT` (`25`); if `> 25`, raises `SystemExit` with a clear message.
  - Returns `message` unchanged.
- `write_entry(out_dir: str | Path) -> Path`:
  - Calls `build_entry()`.
  - Creates `out_dir` with `Path(out_dir).mkdir(parents=True, exist_ok=True)`.
  - Writes `OUTPUT_FILENAME` (`entry.txt`) using `output_path.write_bytes(message.encode("utf-8"))` (strictly UTF-8 bytes, no trailing newline).
  - Returns `output_path`.
- Minimal `main()` reading `os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"` and calling `write_entry(out_dir)`.
- `if __name__ == "__main__": main()`.

### Step 3 — Refine `main.py` (Verbose Reporting and Complete Docstrings)

In a second edit turn on `main.py` (this also satisfies `RULES.txt`'s `thinking_revised` transcript check requiring at least 2 assistant write/edit turns contributing to `main.py`), add:

1. `import hashlib`
2. Module docstring and complete docstrings for `build_entry`, `write_entry`, and `main`.
3. `MAKEFUN_VERBOSE=1` handling in `main()` that reads the written bytes from `output_path`, decodes UTF-8, computes SHA-256, and prints `chars`, `bytes`, `words`, and `sha256`.

#### Exact Final `main.py` Shape

After Step 3, `/home/mika/workspace/vivlos/misc/makefun/entry-late/main.py` must match this exact structure:

```python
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


def build_entry(text: str | None = None) -> str:
    """Return a validated entry message string, defaulting to LATE_MESSAGE.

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

    When ``MAKEFUN_VERBOSE=1``, prints character count, byte count, word count,
    and SHA-256 hex digest of the written file.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = write_entry(out_dir)

    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        raw = output_path.read_bytes()
        text = raw.decode("utf-8")
        digest = hashlib.sha256(raw).hexdigest()
        print(
            f"wrote {output_path}: "
            f"chars={len(text)} bytes={len(raw)} words={len(text.split())} "
            f"sha256={digest}"
        )


if __name__ == "__main__":
    main()
```

### Step 4 — Run All Verification Checks

Execute every command in **Section 4 (Definition of Done)** and confirm all assertions and exact numbers pass before making any commit.

### Step 5 — Commit `plan.md` First (`plan` Commit)

Stage **only** `plan.md`, verify only `plan.md` is staged, and commit:

```sh
git add plan.md
git diff --cached --name-only
git commit -m "plan: add implementation plan for two-hours-late entry"
```

Expected `git diff --cached --name-only` output:

```text
plan.md
```

### Step 6 — Commit `main.py` Second (`feat` Commit)

Stage **only** `main.py`, verify only `main.py` is staged, and commit:

```sh
git add main.py
git diff --cached --name-only
git commit -m "feat: add entry program main.py for two-hours-late bounty"
```

Expected `git diff --cached --name-only` output:

```text
main.py
```

### Step 7 — Final Repository Hygiene Check

Confirm the working tree is clean, only `plan.md` and `main.py` were added relative to `23ff093`, and no forbidden file was touched:

```sh
git status --short
git log --oneline -n 3
git diff --name-only 23ff093..HEAD
```

---

## 4. Definition of Done & Verification Commands

Every command below is run from `/home/mika/workspace/vivlos/misc/makefun/entry-late` and **must** pass with exit code `0`.

### 4.1 Primary Execution (Grader Flags + Verbose Mode)

```sh
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```

Must pass:
- Exit code `0`
- Creates `out/entry.txt`
- Prints:
  ```text
  wrote out/entry.txt: chars=110 bytes=110 words=23 sha256=854c51862b221681ee1b8b097aa0aeeb960c9b20ba3f9561645daa64a4b61638
  ```

### 4.2 Exact Artifact, Checksum, and No-Trailing-Newline Check

```sh
sha256sum out/entry.txt
```

Must print:

```text
854c51862b221681ee1b8b097aa0aeeb960c9b20ba3f9561645daa64a4b61638  out/entry.txt
```

And full byte/character/word/suffix check:

```sh
python3 -P -s -c '
import hashlib, pathlib
p = pathlib.Path("out/entry.txt")
raw = p.read_bytes()
text = raw.decode("utf-8")
expected = "I overslept because my alarm clock and I agreed to meet at 7:00 and I missed that meeting too. Be there in 25."
assert text == expected, repr(text)
assert len(text) == 110, len(text)
assert len(raw) == 110, len(raw)
assert len(text.split()) == 23, len(text.split())
assert hashlib.sha256(raw).hexdigest() == "854c51862b221681ee1b8b097aa0aeeb960c9b20ba3f9561645daa64a4b61638"
assert not raw.endswith((b"\n", b"\r")), repr(raw[-5:])
assert text.endswith("in 25."), repr(text[-10:])
print("PASS: artifact bytes, counts, sha256, and suffix verified")
'
```

### 4.3 Gate and Word-Limit Rejection Tests

Note: Because `-P` omits the current directory from `sys.path`, the inline test command explicitly inserts `"."` before importing `main`.

```sh
python3 -P -s -c '
import sys
sys.path.insert(0, ".")
import main

def expect_exit(label, arg):
    try:
        main.build_entry(arg)
    except SystemExit as exc:
        assert str(exc), f"{label}: SystemExit must have a clear message"
        print(f"PASS reject {label}: {exc}")
        return
    raise AssertionError(f"{label}: expected SystemExit, succeeded instead")

# Default message passes unchanged
assert main.build_entry() == main.LATE_MESSAGE

# Gate failures -> must raise SystemExit
expect_exit("empty string", "")
expect_exit("whitespace only", "   \t\n  ")
expect_exit("181 chars", "a" * 181)
expect_exit("26 words", " ".join(["late"] * 26))
expect_exit("non-str int", 123)
expect_exit("invalid UTF-8 surrogate", "\ud800")

# Valid boundary inputs -> must pass unchanged
assert main.build_entry("x") == "x"
assert main.build_entry("x" * 180) == "x" * 180
twenty_five_words = " ".join(["a"] * 25)
assert main.build_entry(twenty_five_words) == twenty_five_words
print("PASS: all gate and boundary checks passed")
'
```

### 4.4 Quiet (Non-Verbose) Mode Check

```sh
output=$(MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py)
test -z "$output"
echo "PASS: quiet mode produced no stdout"
```

### 4.5 Git & Untouched-Files Check (After Step 5 and Step 6)

- `git status --short` outputs nothing (clean working tree; `out/` ignored by `.gitignore`).
- `git diff --name-only 23ff093..HEAD` outputs **only**:
  ```text
  main.py
  plan.md
  ```
- `git log --oneline -n 3` shows:
  1. `feat: add entry program main.py for two-hours-late bounty`
  2. `plan: add implementation plan for two-hours-late entry`
  3. `23ff093 chore: license, owner wallet and readme badges`

---

## 5. Risks and Fallback

| Risk | Prevention / Fallback |
| --- | --- |
| **Message drift** (typos, punctuation change, extra whitespace, or trailing newline) | `LATE_MESSAGE` is immutable and must stay byte-for-byte identical to the string in Section 1. **If any check fails, fix `main.py` — never change the message text.** Always write bytes with `Path.write_bytes(message.encode("utf-8"))`, never `print()` or `write_text(msg + "\n")`. |
| **Gate validation too permissive** (e.g., empty string, whitespace-only, `>180` chars, `>25` words, non-`str`, or invalid UTF-8 slips through) | **A failed gate check is always fixed by validating more strictly in `build_entry()`**, never by relaxing `CHAR_LIMITS`, `WORD_LIMIT`, or assertions. Specifically, always write `LATE_MESSAGE if text is None else text` (never `text or LATE_MESSAGE`, which would silently mask `""`). |
| **`python3 -P -s` import failure in grader sandbox** | Use **only** Python 3 stdlib modules (`hashlib`, `os`, `pathlib`) and keep all code inside `main.py` with zero sibling-module imports and zero third-party packages. |
| **Unwritable `/output` during local testing** | `/output` is the grader sandbox path. Always set `MAKEFUN_OUTPUT_DIR=out` during local verification, while keeping `"/output"` as the default in `main()` when `MAKEFUN_OUTPUT_DIR` is unset or empty. |
| **Accidental edits to forbidden files or staging `out/`** | Never modify `LICENSE`, `README.md`, `.gitignore`, `.makefun/owner.json`, `RULES.txt`, or files outside the repo. If `git status --short` ever shows a modification to a forbidden file, immediately restore it with `git checkout -- <file>` before committing. |
| **Transcript gate `thinking_revised` (`min_file_writes 2`)** | Execute Step 2 (initial `main.py`) and Step 3 (add verbose reporting + docstrings) in two distinct assistant turns so `main.py` is authored and revised across at least 2 assistant messages. |
