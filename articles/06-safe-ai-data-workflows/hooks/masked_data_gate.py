"""
masked_data_gate.py
-------------------
A pre-action gate for an AI coding tool. Example: a Claude Code
PreToolUse hook (see settings.example.json in this folder).

The important idea: the AI model never runs this script and cannot skip it.
The harness (Claude Code, the program on your machine) runs it every time the
model PROPOSES reading a file, searching files, or running a shell command,
and the harness obeys the answer.

How Claude Code talks to it:
    - The proposed action arrives on stdin as JSON, for example
      {"tool_name": "Read", "tool_input": {"file_path": "/.../qb_raw_export.csv"}, ...}
    - Exit 0  -> no objection; the normal permission rules apply.
    - Exit 2  -> BLOCKED. The action does not run, and the message printed to
                 stderr is shown to the model so it can explain or change course.
    - Exit 1 (or any other code) does NOT block. It is treated as a hook error
      and the action goes ahead. That is why this gate only ever uses 0 or 2,
      and why it blocks (fails closed) if something unexpected happens.

The rules:
    1. Anything that looks like a raw export or the masking key is blocked:
       file names containing "_raw" or "masking_key", or a folder named "raw".
    2. Any other .csv file must pass verify_masking.py's checks against the raw
       file it came from. A file that fails, or that the gate cannot verify,
       is blocked.
    3. Everything else passes through.

Limits (by design, keep them in mind):
    - It reads text. It sees file names in the proposed action, not what a
      Python script might open once it is running. The operating-system
      sandbox is the stronger layer for that.
    - Verification only checks what verify_masking.py checks.
    - It is a control that reduces risk. The human reviewer still owns the
      final call on what data is shared.

Test it with synthetic data before you trust it:  python test_masked_data_gate.py
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE.parent / "data"
sys.path.insert(0, str(DATA_DIR))

# The raw file each shareable CSV is verified against. Adjust for your project.
RAW_REFERENCE = DATA_DIR / "qb_raw_export.csv"

BLOCKED_PATTERNS = [
    r"_raw",            # qb_raw_export.csv, gl_raw.xlsx, ...
    r"masking_key",     # the key that reverses the masking
    r"(^|[\\/])raw[\\/]",  # anything inside a folder named raw/
]
CSV_TOKEN = re.compile(r"[\w.\\/:-]+\.csv", re.IGNORECASE)


def block(reason: str) -> int:
    print(f"MASKED DATA GATE: {reason}", file=sys.stderr)
    return 2


def strings_in(value):
    """Every text value in the proposed action (file paths, commands, search paths)."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from strings_in(v)
    elif isinstance(value, list):
        for v in value:
            yield from strings_in(v)


def main() -> int:
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except json.JSONDecodeError:
        return block("could not read the proposed action, so it is blocked.")

    tool = payload.get("tool_name", "")
    text = "\n".join(strings_in(payload.get("tool_input", {})))

    # Rule 1: raw exports and the masking key are never shared
    for pattern in BLOCKED_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            return block(
                f"{tool} would touch a raw export or the masking key. "
                "Work from the masked file instead (run data/mask_finance_data.py)."
            )

    # Rule 2: any other CSV must pass masking verification
    csv_files = {m.group(0) for m in CSV_TOKEN.finditer(text)}
    if csv_files:
        try:
            from verify_masking import find_masking_problems
        except Exception:
            return block("verify_masking.py could not be loaded, so CSV access is blocked.")

        for name in csv_files:
            path = Path(name)
            if not path.is_absolute():
                cwd = Path(payload.get("cwd") or ".")
                candidates = [cwd / path, DATA_DIR / path.name]
                path = next((c for c in candidates if c.exists()), candidates[0])
            if not path.exists():
                continue  # nothing there to share yet (e.g., a file about to be created)
            try:
                problems = find_masking_problems(path, RAW_REFERENCE)
            except Exception as exc:
                return block(f"{path.name} could not be verified ({exc}), so it is blocked.")
            if problems:
                return block(
                    f"{path.name} failed masking verification: "
                    + "; ".join(problems[:3])
                )

    return 0  # no objection


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # fail closed: an unexpected error must not let data through
        sys.exit(block(f"unexpected error ({exc}), so the action is blocked."))
