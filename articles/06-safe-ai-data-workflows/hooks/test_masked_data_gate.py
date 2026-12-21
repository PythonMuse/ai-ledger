"""
Test the masked data gate with synthetic proposed actions, before trusting it.

Each case is a fake "the AI wants to do this" message, shaped like the JSON
Claude Code sends a PreToolUse hook. We feed it to the gate exactly the way the
harness would (on stdin) and check the exit code: 0 = allowed, 2 = blocked.

No AI tool is needed to run this, and no real data is involved.

Usage:
    python test_masked_data_gate.py
"""

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
GATE = HERE / "masked_data_gate.py"

ALLOWED, BLOCKED = 0, 2

CASES = [
    # (description, tool_name, tool_input, expected exit code)
    ("Read the raw export", "Read",
     {"file_path": str(DATA / "qb_raw_export.csv")}, BLOCKED),
    ("Read the masking key", "Read",
     {"file_path": str(DATA / "masking_key.csv")}, BLOCKED),
    ("Read the verified masked file", "Read",
     {"file_path": str(DATA / "qb_masked_export.csv")}, ALLOWED),
    ("Read a 'masked' file that still leaks a vendor name", "Read",
     {"file_path": str(DATA / "qb_leaky_export.csv")}, BLOCKED),
    ("Shell around the Read rule: cat the raw file", "Bash",
     {"command": "cat data/qb_raw_export.csv"}, BLOCKED),
    ("Shell: print the leaky file", "Bash",
     {"command": f"type {DATA / 'qb_leaky_export.csv'}"}, BLOCKED),
    ("Search inside the raw file", "Grep",
     {"pattern": "ABC", "path": str(DATA / "qb_raw_export.csv")}, BLOCKED),
    ("Harmless shell command", "Bash",
     {"command": "python --version"}, ALLOWED),
    ("Read the article itself", "Read",
     {"file_path": str(HERE.parent / "README.md")}, ALLOWED),
]


def run_gate(tool_name, tool_input):
    payload = {
        "hook_event_name": "PreToolUse",
        "tool_name": tool_name,
        "tool_input": tool_input,
        "cwd": str(HERE.parent),
    }
    result = subprocess.run(
        [sys.executable, str(GATE)],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
    )
    return result.returncode, result.stderr.strip()


def main():
    if not (DATA / "qb_masked_export.csv").exists():
        sys.exit("Run data/mask_finance_data.py first to create the masked file.")

    failures = 0
    for description, tool, tool_input, expected in CASES:
        code, message = run_gate(tool, tool_input)
        ok = code == expected
        failures += not ok
        label = "blocked" if code == BLOCKED else "allowed" if code == ALLOWED else f"exit {code}"
        print(f"[{'PASS' if ok else 'FAIL'}] {description}: {label}")
        if message and (not ok or code == BLOCKED):
            print(f"         {message}")

    print()
    print("All cases passed." if not failures else f"{failures} case(s) failed.")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
