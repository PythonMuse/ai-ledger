"""
Verify that a CSV file has been properly masked before it is shared with AI.

Compares the masked file against the raw file it came from and checks:
    1. Same columns and same number of rows (nothing dropped or added).
    2. Every Vendor value is a placeholder (Vendor_NN).
    3. No real vendor name appears ANYWHERE in the file, in any column,
       including free-text columns like Description. This is where real
       exports leak.
    4. No amount is identical to the raw amount on the same row.

Exit code 0 = passed. Exit code 1 = failed, with the reasons printed.
That exit code is what lets a hook (see ../hooks/) use this script as a gate.

Limits: this checks what it was told to check. A name it was never given
(an employee mentioned in a description, say) will not be caught. A passing
result is evidence for the reviewer, not a sign-off.

Usage:
    python verify_masking.py
    python verify_masking.py <masked.csv> <raw.csv>
"""

import re
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
VENDOR_PATTERN = re.compile(r"^Vendor_\d+$")


def find_masking_problems(masked_file, raw_file):
    """Return a list of problems. An empty list means the file passed."""
    masked = pd.read_csv(masked_file, dtype=str)
    raw = pd.read_csv(raw_file, dtype=str)
    problems = []

    # 1. Shape
    if list(masked.columns) != list(raw.columns):
        problems.append(f"Columns differ from the raw file: {list(masked.columns)}")
    if len(masked) != len(raw):
        problems.append(f"Row count {len(masked)} does not match raw file ({len(raw)})")

    # 2. Vendor placeholders
    if "Vendor" in masked.columns:
        for value in masked["Vendor"].dropna():
            if not VENDOR_PATTERN.match(value):
                problems.append(f"Vendor column is not masked: {value!r}")

    # 3. No real vendor name anywhere in the file
    real_names = [n for n in raw["Vendor"].dropna().unique() if n.strip()]
    for col in masked.columns:
        for row_num, value in masked[col].dropna().items():
            for name in real_names:
                if name.lower() in value.lower():
                    problems.append(
                        f"Real vendor name {name!r} found in column {col!r}, row {row_num + 2}"
                    )

    # 4. Amounts changed
    if "Amount" in masked.columns and len(masked) == len(raw):
        same = (pd.to_numeric(masked["Amount"]) == pd.to_numeric(raw["Amount"]))
        for row_num in same[same].index:
            problems.append(f"Amount on row {row_num + 2} is identical to the raw file")

    return problems


def verify_file_is_masked(masked_file, raw_file):
    problems = find_masking_problems(masked_file, raw_file)
    if problems:
        print(f"FAILED masking validation: {masked_file}")
        for p in problems:
            print(f"  - {p}")
        return False
    print(f"File passed masking validation: {masked_file}")
    return True


if __name__ == "__main__":
    if len(sys.argv) == 3:
        masked_path, raw_path = sys.argv[1], sys.argv[2]
    else:
        masked_path, raw_path = HERE / "qb_masked_export.csv", HERE / "qb_raw_export.csv"
    sys.exit(0 if verify_file_is_masked(masked_path, raw_path) else 1)
