# How to Use AI in Accounting Without Sending the Wrong Data

*A practical guide to data boundaries, masking, and safe AI workflows for finance teams*

---

**By Svetlana Toohey**
*Published March 2026*
*Updated December 2026*

In the previous PythonMuse article, we focused on the first barrier to modern finance automation:

Getting the right tools installed.

Tools like Python, Visual Studio Code, and AI co-pilots can dramatically improve how accounting teams analyze data and automate repetitive work. But once those tools are available, the next question quickly follows:

**How do we use AI without accidentally sending sensitive financial data to the wrong place?**

This is where many organizations hesitate. The concern is understandable. Accounting teams work with information that includes:

- client data
- vendor payments
- payroll records
- internal budgets

So before experimenting with AI-assisted workflows, it helps to understand two important ideas:

**Where AI processing happens** and **what data should be shared.**

---

## Local Processing vs Cloud Processing

One of the biggest misconceptions about AI tools is that everything runs locally on your computer. In reality, there are two different models.

### Local Processing

Some tools run entirely on your machine. Examples include:

- Python scripts
- local data transformations
- data masking or preprocessing
- spreadsheet automation

In these cases, the data never leaves your computer or internal environment.

> **Related read:** Local processing is no longer limited to scripts. An AI model itself can run on hardware your company controls, which changes what confidential work is possible and what you become responsible for. [If the Data Can't Leave, Bring the Model In](../41-bring-the-model-in/) explores that for valuation and M&A work.

### Cloud Processing

Many AI co-pilots work differently. When you ask an AI model to analyze text, generate code, or interpret a file structure, your request may be sent to cloud-hosted servers where the model runs.

![Data Flow: Local vs Cloud Processing](./visuals/06_data_flow.png)
*Figure: How data moves between your computer and AI services.*

What happens to that data afterward depends on the provider, the plan, and increasingly on the model:

- **Consumer and business plans differ.** Personal plans and business plans (team, enterprise, API) usually carry different terms for retention and for training.
- **"Not used for training" is not "not kept."** Business plans commonly keep inputs and outputs for a limited period (for example, 30 days) for safety monitoring.
- **Zero data retention is usually requested, not default,** and some of the newest models may not be offered under it.

Anthropic, the company behind Claude, publishes its current terms on its [API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) page; other providers publish similar pages. Terms change, so read the current page and your own contract. And even with good terms, the safest data is the data that never leaves.

---

## A Simple Rule: Mask Locally First

One of the most effective safeguards is simple:

**Transform sensitive information before sharing it with AI tools.**

Instead of sending real financial records, prepare a masked or synthetic version of the dataset locally.

Examples include:

- replacing real client names with placeholders
- randomizing financial amounts
- removing personal identifiers
- sharing only file structure information

This way, the AI model can still help with tasks like:

- understanding file layouts
- generating automation scripts
- documenting workflows

But the underlying confidential data remains protected.

One honest note on terms: replacing "ABC Construction" with "Vendor_01" and keeping a key that maps it back is **pseudonymization**, not anonymization. The masked file is lower risk, not risk-free. The key is what re-identifies the data, so it stays local, with the same care as the raw file.

---

## Keep the Raw File Out of Reach

Masking alone leaves one gap. Many AI co-pilots now work inside a **harness**, a program on your computer such as Claude Code, OpenAI Codex, or GitHub Copilot's agent mode. A harness works directly in your project folder and can usually open any file in it. If the raw export sits next to the masked one, the AI can simply read the original.

Two practical fixes:

1. **Keep raw exports outside the project folder** the harness works in. It is the simplest control, and it works with every harness.
2. **Block raw files in the harness's permission settings.** In Claude Code, our example harness, that is a few lines in the project's `.claude/settings.json`:

```json
{
  "permissions": {
    "deny": ["Read(**/*_raw_*)", "Read(**/masking_key.csv)"]
  }
}
```

That rule is enforced by the harness itself, not by the AI's good intentions.

> **Go deeper: permission rules vs. hooks.** When a one-line rule is enough, when you need a script, and what each one covers, in [the technical appendix](./technical-appendix.md#4-permission-rule-or-hook).

---

## Safe, Safer, and Safest AI Workflows

Accounting teams do not need to avoid AI entirely. Instead, it helps to think of AI usage as a spectrum.

![Finance Data Risk Pyramid](./visuals/06_risk_pyramid.png)
*Figure: Three tiers of data safety when working with AI tools.*

### Safest: Structure and Metadata Only

In many cases, the AI model does not need actual data at all. You can share things like:

- column names
- file structure
- sample rows with synthetic values
- workflow descriptions

Example prompt:

```
I have a CSV file with columns for Invoice_Number, Vendor_ID, Transaction_Date, and Amount.
Please generate Python code to document the file structure and validate required fields.
```

This approach keeps all real financial data internal.

### Safer: Masked Data

Sometimes the AI needs to see example records to generate better logic. In those cases, prepare a masked dataset first.

Example transformation:

| Field | Original | Masked |
|-------|----------|--------|
| Vendor | ABC Construction | Vendor_01 |
| Amount | $12,458 | $8,200 |

The structure remains intact, but sensitive details are removed.

### Use Caution: Raw Data

Sending raw financial data to external AI systems introduces additional risk and should be considered carefully.

Examples include:

- payroll data
- customer information
- bank account numbers
- personally identifiable information

Many organizations prohibit sharing these categories with AI tools unless specific approvals are in place.

---

## A Simple Data Classification Approach

One practical way to guide AI usage is to categorize finance data into three groups.

### Category 1 -- Safe for AI

Generally safe to share:

- file structures
- column names
- workflow descriptions
- documentation drafts
- code snippets

### Category 2 -- Mask Before Sharing

Use masking or anonymization first:

- vendor names
- invoice numbers
- transaction amounts
- internal project identifiers

### Category 3 -- Do Not Share

Avoid sending to external AI systems:

- social security numbers
- bank account details
- payroll records
- personal addresses
- confidential contracts

This simple classification helps teams experiment with AI responsibly.

---

## Practical Demo: Safe AI Workflow for Accounting Data

Let's walk through a complete example. We'll show how an accounting team could safely use AI to help analyze a QuickBooks-style report without sending sensitive data to the cloud.

### Step 1 -- Sample Accounting Data

Many accounting systems export reports like this:

```csv
Transaction_ID,Date,Vendor,Account,Description,Amount
1001,2025-01-01,ABC Construction,Repairs & Maintenance,Roof repair,12450
1002,2025-01-03,Staples,Office Supplies,Printer paper,320
1003,2025-01-04,Delta Airlines,Travel,Flight to conference,850
1004,2025-01-05,ADP Payroll,Payroll Expense,Payroll processing,24500
1005,2025-01-08,Office Depot,Office Supplies,Desk chair,475
1006,2025-01-10,United Healthcare,Insurance,Monthly premium,8900
1007,2025-01-12,FedEx,Shipping,Client deliverables,210
1008,2025-01-15,ComEd,Utilities,Electric bill,1850
1009,2025-01-18,ABC Construction,Repairs & Maintenance,HVAC service,6200
1010,2025-01-20,ADP Payroll,Payroll Expense,Payroll processing,24500
```

This file is available at [`data/qb_raw_export.csv`](./data/qb_raw_export.csv).

This file contains sensitive information: vendor names, transaction amounts, and internal accounts. This is not what we want to send to AI.

### Step 2 -- Mask the Data Locally

Before sharing anything with AI, we run a masking script on our own machine. Here is the heart of it:

```python
# data/mask_finance_data.py (excerpt)

# 1. Stable vendor placeholders: the same vendor always gets the same code
vendor_map = {
    vendor: f"Vendor_{i:02d}"
    for i, vendor in enumerate(df["Vendor"].unique(), start=1)
}
df["Vendor"] = df["Vendor"].map(vendor_map)

# 2. One hidden scale factor for every amount (between 0.50 and 1.50)
factor = 0.5 + secrets.randbelow(10_001) / 10_000
df["Amount"] = (df["Amount"] * factor).round(2)

# 3. Save the masked file to share, and a key that stays local
df.to_csv(output_file, index=False, float_format="%.2f")
key.to_csv(key_file, index=False)   # never shared
```

The full script is at [`data/mask_finance_data.py`](./data/mask_finance_data.py); it uses only pandas and Python's standard library. Two design choices matter:

- **Repeat vendors stay recognizable.** ABC Construction appears twice in the raw file, and so does `Vendor_01` in the masked one, so the AI can still spot recurring payments and duplicates.
- **Amounts are scaled, not scrambled.** Every amount is multiplied by the same hidden factor. Payroll is still the largest line and shipping the smallest, so code written against the masked file behaves the same way on the real one. The real amounts, and the factor, never leave your machine.

The masked output (your amounts will differ, because the factor is drawn fresh on every run):

```csv
Transaction_ID,Date,Vendor,Account,Description,Amount
1001,2025-01-01,Vendor_01,Repairs & Maintenance,Roof repair,17982.78
1002,2025-01-03,Vendor_02,Office Supplies,Printer paper,462.21
1003,2025-01-04,Vendor_03,Travel,Flight to conference,1227.74
1004,2025-01-05,Vendor_04,Payroll Expense,Payroll processing,35387.80
1005,2025-01-08,Vendor_05,Office Supplies,Desk chair,686.09
```

The script also writes `masking_key.csv`, which maps placeholders back to real vendors and records the factor. It is treated like the raw export: local only, never shared, and not even committed to this repository.

### Step 3 -- Verify Before Sharing

Masking can go wrong quietly: a missed column, a vendor name hiding in a description, the script run on the wrong file. So before anything is shared, we run a verification script that compares the masked file against the raw one:

```python
# data/verify_masking.py (excerpt)

# Every vendor value must be a placeholder
for value in masked["Vendor"].dropna():
    if not VENDOR_PATTERN.match(value):
        problems.append(f"Vendor column is not masked: {value!r}")

# No real vendor name may appear ANYWHERE: any column, including descriptions
for col in masked.columns:
    for row_num, value in masked[col].dropna().items():
        for name in real_names:
            if name.lower() in value.lower():
                problems.append(f"Real vendor name {name!r} found in column {col!r}")

# No amount may be identical to the raw amount on the same row
```

The full script is at [`data/verify_masking.py`](./data/verify_masking.py); it also confirms no rows or columns were dropped. To see it catch something, try it on [`data/qb_leaky_export.csv`](./data/qb_leaky_export.csv), a synthetic "masked" file whose vendor column looks perfect but whose description still reads "ABC Construction roof repair":

```
FAILED masking validation: data/qb_leaky_export.csv
  - Real vendor name 'ABC Construction' found in column 'Description', row 2
```

A vendor-column-only check would have missed that, and real exports are full of leaks like it.

### Step 4 -- Make the Check Automatic: a Hook

Step 3 has a catch: a verification script only protects you if someone remembers to run it, every time. That makes it a request, not a control.

A **hook** closes that gap. It is a small script that the harness itself runs automatically before an action, such as reading a file or running a command, and that can block the action. The key word is *itself*. The AI model does not run the hook and cannot skip it or be talked out of it. The harness, the program around the model, runs it every time and obeys the answer. It is the difference between a policy manual that says "do not post to a closed period" and an accounting system that refuses the posting.

Our example, built for Claude Code, is [`hooks/masked_data_gate.py`](./hooks/masked_data_gate.py). It runs before every file read, search, or shell command the AI proposes, blocks anything touching a raw export or the masking key, and only lets a CSV through if it passes the Step 3 verification. Wiring it up takes a few lines of settings ([`hooks/settings.example.json`](./hooks/settings.example.json)):

```json
"hooks": {
  "PreToolUse": [
    {
      "matcher": "Read|Grep|Bash",
      "hooks": [
        { "type": "command",
          "command": "python \"$CLAUDE_PROJECT_DIR/hooks/masked_data_gate.py\"" }
      ]
    }
  ]
}
```

Other harnesses offer similar gates under their own names. And you do not need to write one by hand. You need to know to ask your AI co-pilot for one, and then to test it with synthetic data before you trust it. Our test script, [`hooks/test_masked_data_gate.py`](./hooks/test_masked_data_gate.py), runs nine synthetic cases against the gate, including several attempts to get around it.

> **Go deeper: how hooks work, and how to get one built.** Why the harness and not the model makes a hook a real control, a prompt you can adapt for any harness, and how to test the result, in [the technical appendix](./technical-appendix.md#2-who-runs-the-hook-the-harness-not-the-model).

For more examples of control hooks and data handling patterns, see the [AI Accounting Framework: Hooks as Controls](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/06-hooks-as-controls).

### Step 5 -- AI Processing

Once the file is verified as masked, it can be used with AI.

Example prompt to your AI co-pilot:

```
I have a masked accounting transaction file with the following columns:
Transaction_ID, Date, Vendor, Account, Description, Amount.

Please generate Python code that summarizes total spending by account category.
```

The AI can now help with analysis logic, visualization, and documentation, without ever seeing the real vendors or the real amounts. You then run the code it wrote on the real data, locally, and review the results yourself.

![Safe AI Workflow](./visuals/06_safe_workflow.png)
*Figure: Complete workflow from raw data to AI-assisted output.*

---

## Boundaries and Preprocessing

In practice, many organizations implement a simple workflow:

1. Export financial data from the accounting system, to a folder the harness cannot reach
2. Mask it locally, and keep the masking key local
3. Verify the masked file against the raw one
4. Let a hook or permission setting enforce the boundary, so it does not depend on memory
5. Use AI assistance for code generation and documentation, on the masked file only
6. Apply the resulting scripts internally to the real data, and review the output

This approach allows finance teams to benefit from AI while maintaining strong data governance.

In fact, similar models are already used when companies share information with consultants, auditors, payroll processors, and shared service centers.

The key difference is not whether data leaves the organization, but **how that data is governed and protected.**

---

## Project Structure

The complete demo lives in the [article's GitHub folder](https://github.com/PythonMuse/ai-ledger/tree/main/articles/06-safe-ai-data-workflows). All data is synthetic.

```
articles/06-safe-ai-data-workflows/
├── README.md                     ← this article
├── technical-appendix.md         ← how hooks work, how to prompt for one, how to test it
├── visuals/                      ← diagrams and infographics
├── data/
│   ├── qb_raw_export.csv         ← sample QuickBooks-style export (synthetic)
│   ├── qb_masked_export.csv      ← masked version, safe to share
│   ├── qb_leaky_export.csv       ← a "masked" file that still leaks, for testing
│   ├── mask_finance_data.py      ← masking script (also writes masking_key.csv, local only)
│   └── verify_masking.py         ← verification script
├── hooks/
│   ├── masked_data_gate.py       ← pre-action gate (Claude Code hook example)
│   ├── settings.example.json     ← permission rule + hook wiring
│   └── test_masked_data_gate.py  ← synthetic test cases for the gate
└── generate_visuals.py           ← reproduce all visuals
```

---

## The Goal Is Responsible Adoption

AI tools can dramatically improve productivity in accounting. They can help teams:

- understand messy data exports
- automate repetitive tasks
- document processes
- build more reliable workflows

But responsible adoption means understanding what information should be shared and what should remain internal.

Starting with simple guardrails -- such as masking data locally and sharing only what is necessary -- allows finance teams to explore AI safely.

**Responsible AI adoption in finance is not about avoiding the technology. It is about designing workflows where sensitive data stays protected while the tools still help us work smarter.**

---

*Related: [Getting the Right Tools Installed](../03-getting-the-right-tools-installed/) | [AI in Accounting Is Not the Wild West Anymore](../04-ai-governance-in-accounting/) | [AI Governance for Controllers](../07-ai-governance-for-controllers/) | [The Power of Skills and Agents](../17-skills-and-agents-for-accountants/) | [Your First CLAUDE.md](../17b-your-first-claude-md/) | [Model Selection Is an Accounting Control](../36-model-selection-is-a-control/) | [When the Invoice Starts Giving Orders](../37-when-the-invoice-gives-orders/) | [Your AI Workflow Was Approved. Did Anyone Read the Customer Contract?](../38-ai-workflow-customer-contract/) | [If the Data Can't Leave, Bring the Model In](../41-bring-the-model-in/) | [AI Helped Me Build It. AI Does Not Have to Run It.](../42-ai-helped-me-build-it/) | [AI Accounting Framework](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework) | [Technical Appendix](./technical-appendix.md)*

*© 2026 PythonMuse LLC. Content licensed under [CC BY-NC-SA 4.0](../../LICENSE); code licensed under [MIT](../../LICENSE-CODE).*
