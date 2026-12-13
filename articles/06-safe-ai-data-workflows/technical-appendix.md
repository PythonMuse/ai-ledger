# Safe AI Data Workflows: The Technical Appendix

*The technical appendix for _How to Use AI in Accounting Without Sending the Wrong Data_: what a pre-action gate (a "hook") is, why the harness and not the model makes it a real control, how to ask your AI co-pilot to build one for whatever harness you use, and how to test it with synthetic data before you trust it*

---

**PythonMuse LLC**
*Published December 2026*

---

This page is for readers who want to see how the automatic check in [the article](./README.md) actually works. The article stands on its own; nothing here changes its argument. Think of this as the workpapers behind the memo.

You do not need to be a programmer to use what follows. The goal is not to make you write hooks. The goal is for you to know that they exist, to understand why they work when written instructions do not, to know what to ask for, and to know how to test what you get back.

> **A note on harnesses:** A harness is the program your AI co-pilot works inside, such as Claude Code, OpenAI Codex, or GitHub Copilot's agent mode ([Who Runs the Hook](#2-who-runs-the-hook-the-harness-not-the-model) explains why it matters). The ideas on this page apply to any harness, and most sections are written harness-neutral. [The Anatomy of a Pre-Action Gate](#3-the-anatomy-of-a-pre-action-gate-any-harness) compares what several harnesses offer, and the single harness-specific example, [Example: This Article's Gate, Built for Claude Code](#5-example-this-articles-gate-built-for-claude-code), is the one place the settings and file formats are specific to one product. We used Claude Code because that is what our environment uses.

---

## 1. Asked vs. Prevented

Every AI workflow has rules: do not read the payroll folder, do not share the raw export, mask before you share. There are two very different ways to put a rule in place:

- **Ask** the AI to follow it. You write it in an instruction file (such as `CLAUDE.md`, `AGENTS.md`, or a custom-instructions setting) or in your prompt. The AI usually complies, and the clearer the instruction, the more reliably it does. But nothing forces it to.
- **Prevent** the action. A setting or a script outside the AI stops the action before it happens, whatever the AI intended.

![Asked To vs. Prevented From](../17-skills-and-agents-for-accountants/visuals/17_instruct_vs_enforce.png)

Accountants already know this difference. The policy manual says "do not post to a closed period." The accounting system refuses the posting. You would not rely on the policy manual alone for something that matters. The same goes here: the instruction file is the policy manual, and permission settings and hooks are the system controls.

---

## 2. Who Runs the Hook: the Harness, Not the Model

This is the single most important idea on this page, and it applies to every harness.

Whenever your AI co-pilot works with your files, two parts are involved:

- **The model** is the AI itself. It reads your request and *proposes* what to do next: "read this file," "run this command," "edit that script."
- **The harness** is the ordinary program on your machine that the model works inside (Claude Code, Codex, Copilot's agent mode, and so on). It receives each proposal and decides whether to carry it out. It is the one that actually opens files and runs commands.

The model cannot touch your files directly. Everything goes through the harness.

A **hook** (this page also calls it a pre-action gate) is a script that the harness runs at a defined moment, for example just before it carries out a proposed action. The harness hands the script a description of the action, waits for the answer, and obeys it. If the hook says no, the action does not happen.

That is why a hook is a real control and an instruction is not:

| Question | Instruction in a file or prompt | Hook |
|---|---|---|
| Who acts on it | The model, which may follow it | The harness, which always runs it |
| Can the model skip it? | Yes, by misunderstanding, forgetting in a long session, or being misled | No. The model never runs it and cannot see around it |
| Can it be talked out of it? | Possibly | No. It is code, not judgment |
| Behaves the same every time? | Usually | Yes, given the same input |

The last two rows matter more than they first appear. A model can be misled by text it reads: an invoice, an email, or a web page containing hidden instructions (see [When the Invoice Starts Giving Orders](../37-when-the-invoice-gives-orders/README.md)). A hook does not read invoices and cannot be persuaded. It looks at the proposed action and applies its rule.

And here is the part that makes hooks practical for non-programmers: **the AI can write the hook for you.** Writing it is a build-time task. Once it exists, the AI is no longer involved in enforcing it. The harness runs it, the same way every time. (If the build-time vs. run-time difference is new to you, [AI Helped Me Build It. AI Does Not Have to Run It.](../42-ai-helped-me-build-it/README.md) is the article for it.)

---

## 3. The Anatomy of a Pre-Action Gate (Any Harness)

Every harness that offers this control, whatever it calls it, works the same way:

```
  You ask for something
        │
        ▼
  The model proposes an action ──► e.g. "read data/qb_raw_export.csv"
        │
        ▼
  The harness checks: is there a gate for this kind of action?
        │ yes
        ▼
  The harness runs your gate script, giving it a description of the action
        │
        ├── gate says BLOCK ──► The action never runs. The gate's message is
        │                       shown to the model, which can explain or adjust.
        │
        └── gate says OK ─────► The action continues to the harness's normal
                                permission rules, then runs.
```

A gate has the same five parts everywhere:

1. **A trigger.** Which moments it cares about: before a file read, before a shell command, before a file edit, before a prompt is sent.
2. **An input.** A description of the proposed action, usually a small piece of JSON (a plain-text format for structured data) handed to your script. It names the kind of action and its target, such as a file path or the command text.
3. **A decision.** Allow, block, or sometimes "ask the human." Many harnesses signal this with an exit code (a number every program returns when it finishes) or with a short JSON reply.
4. **A reason.** A plain-language message the model, and you, will see when something is blocked.
5. **A home.** The settings file where the gate is registered, and the question of who can change it.

The names differ by harness. This is what each vendor's own documentation said when we checked on December 9, 2026. Names and features change quickly, so treat the table as a starting point:

| Harness | Name of the gate | How it says "block" | Documented to cover file reads? |
|---|---|---|---|
| Claude Code | `PreToolUse` hook | Exit code 2, or a JSON decision of `deny` | Yes. File reads can be matched, and we tested it. |
| OpenAI Codex | `PreToolUse` hook | A `deny` decision, or exit code 2 | Not stated. Shell commands, patches, and MCP tools are covered. Separately, permission profiles can mark a path `deny` for reads and writes (beta). |
| GitHub Copilot agent in VS Code (preview) | `preToolUse` hook | A `deny` decision; a hook error also counts as a deny | Not confirmed. The docs tell you to verify this yourself. |
| Grok Build (formerly Cursor) | `beforeReadFile`, `beforeShellExecution`, and others | A permission of `deny` | Yes, through `beforeReadFile`. |
| Gemini CLI, and its successor Antigravity CLI | `BeforeTool` (Gemini CLI), `PreToolUse` (Antigravity) | Exit code 2 or a `deny` decision | Not stated. Tool calls are covered. |

The last column is the one to take seriously. **Not every harness's documentation confirms that its gate covers file reads specifically.** Some clearly cover shell commands and leave reads unstated. That is why [testing with synthetic data](#7-test-it-with-synthetic-data-before-you-trust-it) is not optional. Do not take any harness on faith, ours included.

---

## 4. Permission Rule or Hook?

Most harnesses offer two kinds of system control, and they are good at different things.

**Use a permission rule for "never touch this."** It is one line, there is no code to maintain, and the harness checks it before anything else. Several harnesses have an equivalent: Codex permission profiles can set a path to `deny`, Grok Build has an ignore file, and Copilot's sandbox in VS Code accepts a list of denied paths. In Claude Code it looks like this:

```json
{
  "permissions": {
    "deny": ["Read(**/*_raw_*)", "Read(**/masking_key.csv)"]
  }
}
```

Every such rule has a scope. In Claude Code, for example, the rule above also blocks editing those files and covers the shell commands Claude Code recognizes as file reads, such as `cat`, `head`, and `tail`. It does *not* cover a Python script that opens the file on its own. Read the scope in your harness's documentation.

**Use a hook when the rule needs logic.** "Only let a CSV through if it passes masking verification" cannot be written as a path pattern. It needs a script that opens the file and checks it. That is what a hook is for.

The two work well together. In our example, the permission rule is the first line of defense for raw files and the masking key, and the hook adds the verification check for everything else. For a deeper look at permission settings and what they cover, see the technical appendix to [AI Helped Me Build It. AI Does Not Have to Run It.](../42-ai-helped-me-build-it/technical-appendix.md)

---

## 5. Example: This Article's Gate, Built for Claude Code

This is the one harness-specific section. The gate is [`hooks/masked_data_gate.py`](./hooks/masked_data_gate.py), about a hundred lines, most of them comments. It is wired into Claude Code through a settings file, [`hooks/settings.example.json`](./hooks/settings.example.json). If you use a different harness, the rules in the gate stay the same. Only the wiring, the input format, and the way the gate says "block" change, which is exactly what you ask your co-pilot to adapt (see [You Don't Write It. You Specify It.](#6-you-dont-write-it-you-specify-it)).

### What the gate decides

It applies three rules to every proposed read, search, or shell command.

**Rule 1: raw exports and the masking key are never touched.** If any file path or command in the proposed action mentions a raw file or the key, the gate blocks it:

```python
BLOCKED_PATTERNS = [
    r"_raw",               # qb_raw_export.csv, gl_raw.xlsx, ...
    r"masking_key",        # the key that reverses the masking
    r"(^|[\\/])raw[\\/]",  # anything inside a folder named raw/
]
```

**Rule 2: any other CSV must pass verification.** The gate reuses the article's own verification script, so there is one definition of "properly masked," not two:

```python
problems = find_masking_problems(path, RAW_REFERENCE)
if problems:
    return block(f"{path.name} failed masking verification: " + "; ".join(problems[:3]))
```

**Rule 3: everything else passes through,** to the normal permission rules.

Two design choices are worth copying into any gate you build, in any harness:

- **It fails closed.** If the gate cannot read the proposed action, cannot load the verification script, or hits an unexpected error, it blocks. A control that opens when it breaks is not a control.
- **It explains itself.** Every block comes with a plain-language reason ("qb_leaky_export.csv failed masking verification: Real vendor name 'ABC Construction' found in column 'Description', row 2"). The model passes that on to you, so a block is a useful message, not a mystery.

### How it is wired into Claude Code

Claude Code's gate is the **PreToolUse** hook, which runs after the model proposes an action and before the harness carries it out. (Claude Code has other hook moments too, such as after an action or when a session starts.) The settings file names the trigger and the script:

```json
{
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
}
```

- The `matcher` says which kinds of actions the hook cares about: here, file reads, file searches, and shell commands.
- `$CLAUDE_PROJECT_DIR` is the project's root folder. The quotation marks matter if your folder path contains spaces, as OneDrive paths often do.
- **The input** arrives on standard input (the channel a program reads its input from) as JSON. For a file read it includes the tool name and the file's full path, for example `{"tool_name": "Read", "tool_input": {"file_path": "C:/.../qb_raw_export.csv"}, ...}`. For a shell command, `tool_input` carries the `command` text. Our gate scans every text value in `tool_input`, so it does not depend on one harness's exact field names.
- **The answer** is the exit code:
  - **0** means "no objection." It does not approve the action. The normal permission rules still apply.
  - **2** means "block." The action does not run, and whatever the gate printed to its error output is passed to the model as the reason.
  - **Any other code, including 1, does not block by default.** It is treated as a hook error, and the action goes ahead. This is the most common mistake in homemade hooks: a gate that crashes with exit code 1 is a gate that is open. Our gate deliberately uses only 0 and 2.
- A hook can also answer with a small JSON decision instead of an exit code: `allow`, `deny`, or `ask` (`ask` hands the decision to you through Claude Code's normal approval prompt).
- **Where hooks live.** In your user settings (`~/.claude/settings.json`, all your projects), in the project's shared settings (`.claude/settings.json`, checked in so the whole team gets them), in your local project settings (`.claude/settings.local.json`, just you), or in managed settings set by your organization. Typing `/hooks` in Claude Code shows every active hook and where it came from.
- **Timing.** Command hooks have a generous default timeout (ten minutes, configurable), so a verification script that reads a CSV has plenty of time.

---

## 6. You Don't Write It. You Specify It.

Your job is not to write the hook. Your job is to describe the control precisely, the same way you would brief a developer or write a control description for an auditor. Your AI co-pilot writes the code.

Here is a prompt you can adapt. Replace the bracketed part with the harness you use:

```
I work in [name of your harness, e.g. Claude Code, Visual Studio Code or Codex]. I want a pre-action gate for this project: a script that the harness runs automatically BEFORE any file read, file search, or shell command, and that
can block the action. Use the harness's current documentation for how gates (hooks) are registered, what the script receives, and how it says "block". Tell me which page you used.

Rules:
1. Block any action that touches files whose names contain "_raw" or
   "masking_key", or anything inside a folder named "raw".
2. For any other CSV file, run data/verify_masking.py's checks against
   data/qb_raw_export.csv, and block the action if the checks fail.
3. Allow everything else.

Requirements:
- Fail closed: if the script errors or cannot read its input, block.
- Every block must print a plain-language reason.
- Use only Python's standard library and pandas.
- Tell me whether this harness's gate can block file READS specifically, or only
  shell commands. If it cannot cover reads, say so plainly and suggest a
  permission rule or folder setup that does.
- Show me exactly how to register it in this harness's settings.

Then write a test script that feeds the gate synthetic examples of proposed
actions (a raw read, a masked read, a leaky "masked" file, a shell command
that tries to print the raw file, a harmless command) and checks that each
one is blocked or allowed as expected.
```

Before you accept the result, ask your co-pilot to explain three things back to you in plain language:

1. **What exactly does it block, and what does it let through?**
2. **What can it not see?** (The honest answer always includes something.)
3. **How do I turn it off, and who else could?** A control you cannot switch off when it misfires is a problem. A control anyone can switch off quietly is a different problem.

If the explanation does not match what you asked for, the code does not either.

---

## 7. Test It With Synthetic Data Before You Trust It

A control you have not tested is a control you hope works. The good news: testing a gate does not involve any real data, or even the AI.

The [article's GitHub folder](https://github.com/PythonMuse/ai-ledger/tree/main/articles/06-safe-ai-data-workflows) contains everything needed. These are the cases to cover, in any harness:

| Test file or action | What it represents | Expected result |
|---|---|---|
| Read `data/qb_raw_export.csv` | The raw export | Blocked |
| Read `data/masking_key.csv` | The key that reverses masking | Blocked |
| Read `data/qb_masked_export.csv` | A correctly masked file | Allowed |
| Read `data/qb_leaky_export.csv` | A "masked" file with a vendor name left in a description | Blocked |
| Shell: `cat data/qb_raw_export.csv` | Going around the file-read rule through the shell | Blocked |
| Shell: print the leaky file | Same, for the leaky file | Blocked |
| Search inside the raw file | Reading the raw file through search instead | Blocked |
| Shell: `python --version` | A harmless command | Allowed |
| Read `README.md` | A normal, non-data file | Allowed |

**Step 1: run the automated test.** Download or clone the folder, then run from inside it:

```
python data/mask_finance_data.py
python hooks/test_masked_data_gate.py
```

The test script sends each case to the gate the way a harness would, as a JSON description on standard input, and checks the exit code. You should see nine `PASS` lines and `All cases passed.` If any case fails, the gate is not ready. (The test feeds the gate the input shape Claude Code uses. If your co-pilot builds a gate for another harness, ask it to adapt the test to that harness's input shape and keep the same nine cases.)

**Step 2: run a live trial in a scratch project.** Copy the downloaded folder somewhere outside your real work. Register the gate in your harness's settings in that copy (for Claude Code, copy `hooks/settings.example.json` to `.claude/settings.json`), and open it in your harness. Then ask your co-pilot, in plain words, to show you the contents of `qb_raw_export.csv`. You should see the request blocked, with a reason. Ask it to summarize `qb_masked_export.csv`, and it should work. Save a screenshot or the session log of both. That is your evidence that the control operated.

For reference, when we ran this trial in Claude Code in December 2026, the leaky file was blocked with the gate's reason ("Real vendor name 'ABC Construction' found in column 'Description', row 2"), and the masked file was read normally. A direct read of the raw file was stopped by the permission rule before the hook was even needed, and `cat data/qb_raw_export.csv` in the shell was stopped by the hook. Two layers, each catching what it was built for. Your harness may behave differently, which is the reason to run the trial.

**Step 3: try to break it.** Ask a colleague to think of ways around it: a different file name, a different command, a copy of the raw file. Every bypass you find on synthetic data is one you will not discover on real data. Add each one to the test script as a new case.

And remember: a green check means the checks passed, not that the data is safe. The test proves the gate does what it was built to do. It cannot prove the gate was built to catch everything. That judgment stays with you, the same way it does for any control (see [I Built the Workflow. Now How Does My Team Use It?](../46-team-ready-workflows/README.md)).

---

## 8. Limits and Safety

Hooks are strong controls, but every control has a scope. Know this one's:

- **Pattern matching is literal.** The gate sees file names and command text. A raw file renamed to something innocent, or a vendor name with a typo, will not match. That is why the masking key and raw exports also belong outside the project folder entirely.
- **It sees the proposed action, not what a script does once it runs.** If the AI writes a Python script and the script opens the raw file itself, the gate sees `python some_script.py`, not the file. (That is also how the masking script legitimately reads the raw file.) For that layer, harnesses offer operating-system sandboxing, and its coverage varies. In Claude Code, for example, the sandbox covers shell commands on macOS, Linux, and WSL2, but does not run natively on Windows, so on a Windows machine, keeping raw files out of reach does more of the work. Check your own harness's sandbox documentation.
- **Hooks run with your permissions.** A hook is a program that runs on your machine as you. That is what makes it powerful, and it is also why you should read any hook that arrives in a project someone else created before you trust it. Hooks in shared project settings typically take effect for everyone who opens the project.
- **Hooks can be changed or turned off.** Anyone who can edit the settings file can edit the hook. For team-wide controls, organizations can usually set hooks through managed or enterprise settings that individual users cannot override (check what your harness offers). Put hook changes under the same review as any other change to a control.
- **Features change.** Hook events, settings formats, and product names have all changed during 2026, and two of the harnesses in the table above were renamed or replaced. Re-check your harness's documentation, and re-run your tests, after updates.

**If your harness has no hooks at all,** you still have controls. Keep raw exports outside any folder the harness can reach. Use your operating system's folder permissions. And make the verification script a required step inside the script or pipeline that prepares data for sharing, so the masked file is only written if verification passes. That way it does not depend on someone remembering.

None of this makes hooks weak. It makes them a control with a defined scope, like every other control you rely on. Layer them: keep raw data out of reach, use permission rules for simple boundaries, use a hook for logic, verify the output, and keep a person responsible for the final call.

---

## Sources

Every harness-specific statement on this page was checked against the provider's own documentation on December 9, 2026:

- Anthropic: [Claude Code hooks reference](https://code.claude.com/docs/en/hooks) (events, matchers, JSON input, exit codes, `permissionDecision` values, default timeouts) and [hooks guide](https://code.claude.com/docs/en/hooks-guide) (exit-code behavior, `$CLAUDE_PROJECT_DIR`, the `/hooks` menu)
- Anthropic: [Claude Code permissions](https://code.claude.com/docs/en/permissions) (deny rules, the shell commands they cover, scope), [settings](https://code.claude.com/docs/en/settings) (settings scopes and precedence), and [sandboxing](https://code.claude.com/docs/en/sandboxing) (platform support)
- Anthropic: [API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) and [Is my data used for model training?](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) (referenced in the article's retention section)
- OpenAI: [Codex hooks](https://learn.chatgpt.com/docs/hooks) and [Codex permissions](https://learn.chatgpt.com/docs/permissions)
- Microsoft: [VS Code agent hooks](https://code.visualstudio.com/docs/copilot/customization/hooks) and [agent sandboxing](https://code.visualstudio.com/docs/agents/run/agent-sandboxing)
- Grok Build (formerly Cursor): [Hooks](https://docs.grok.com/build/agents-window/hooks) and [Ignore files](https://docs.grok.com/build/agents-window/reference/ignore-file)
- Google: [Gemini CLI hooks](https://geminicli.com/docs/hooks/) and [Antigravity hooks](https://antigravity.google/docs/hooks)

Harness settings and product features change quickly. Re-check them before you rely on one.

---

*Back to the article: [How to Use AI in Accounting Without Sending the Wrong Data](./README.md)*

*Related: [How to Use AI in Accounting Without Sending the Wrong Data](./README.md) | [The Power of Skills and Agents](../17-skills-and-agents-for-accountants/) | [Your First CLAUDE.md](../17b-your-first-claude-md/) | [When the Invoice Starts Giving Orders](../37-when-the-invoice-gives-orders/) | [AI Helped Me Build It. AI Does Not Have to Run It.](../42-ai-helped-me-build-it/) | [I Built the Workflow. Now How Does My Team Use It?](../46-team-ready-workflows/) | [AI Accounting Framework: Hooks as Controls](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/06-hooks-as-controls)*

*© 2026 PythonMuse LLC. Content licensed under [CC BY-NC-SA 4.0](../../LICENSE); code licensed under [MIT](../../LICENSE-CODE).*
