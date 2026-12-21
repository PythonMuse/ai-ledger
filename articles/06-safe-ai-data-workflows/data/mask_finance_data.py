"""
Mask sensitive fields in an accounting data export, locally, before any AI sees it.

What it does:
    - Vendor names become stable placeholders (Vendor_01, Vendor_02, ...).
      The same vendor always gets the same placeholder, so repeat vendors
      still look like repeat vendors.
    - Every amount is multiplied by ONE hidden scale factor. Proportions and
      rankings survive (payroll is still the biggest line, shipping still the
      smallest), so code the AI writes against the masked file still works on
      the real one. The actual dollars do not survive.

What it writes:
    qb_masked_export.csv  - the file you may share with an AI tool
    masking_key.csv       - LOCAL ONLY. It maps placeholders back to real
                            vendors and records the scale factor. Anyone with
                            this file can re-identify the data. Never share it,
                            never put it in a folder your AI tool can read.

Note on terms: because the key can reverse the masking, this is
pseudonymization, not anonymization. Treat the masked file as reduced-risk,
not risk-free.

Usage:
    python mask_finance_data.py
    python mask_finance_data.py <raw.csv> <masked.csv> <key.csv>
"""

import secrets
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent


def mask_finance_file(input_file, output_file, key_file):
    df = pd.read_csv(input_file)

    # 1. Stable vendor placeholders
    vendor_map = {
        vendor: f"Vendor_{i:02d}"
        for i, vendor in enumerate(df["Vendor"].unique(), start=1)
    }
    df["Vendor"] = df["Vendor"].map(vendor_map)

    # 2. One hidden scale factor for every amount (between 0.50 and 1.50).
    #    secrets gives an unpredictable value; it is recorded only in the key.
    factor = 1.0
    while factor == 1.0:  # a factor of exactly 1 would leave amounts unchanged
        factor = 0.5 + secrets.randbelow(10_001) / 10_000
    df["Amount"] = (df["Amount"] * factor).round(2)

    df.to_csv(output_file, index=False, float_format="%.2f")

    # 3. The key stays local. It is what makes this reversible.
    key = pd.DataFrame(
        [{"type": "vendor", "original": v, "placeholder": p} for v, p in vendor_map.items()]
        + [{"type": "amount_scale_factor", "original": "", "placeholder": f"{factor:.4f}"}]
    )
    key.to_csv(key_file, index=False)

    print(f"Masked file created: {output_file}")
    print(f"  {len(vendor_map)} vendors replaced, {len(df)} amounts scaled")
    print(f"Local-only key written: {key_file}  (do not share)")


if __name__ == "__main__":
    if len(sys.argv) == 4:
        mask_finance_file(*sys.argv[1:])
    else:
        mask_finance_file(
            HERE / "qb_raw_export.csv",
            HERE / "qb_masked_export.csv",
            HERE / "masking_key.csv",
        )
