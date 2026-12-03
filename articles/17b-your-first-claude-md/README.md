# Your First CLAUDE.md: How Accountants Brief the Agent

*The most important document you will write in an AI-assisted accounting workflow is not a spreadsheet*

---

**By Svetlana Toohey**
*Published April 2026*
*Updated December 2026*

![Your First CLAUDE.md](./visuals/17b_visual_front.png)

In [The Power of Skills and Agents](../17-skills-and-agents-for-accountants/README.md), we talked about skills and agents — and the idea that an agent is the AI model plus its instructions, its skills, its tools, and the environment it runs in. In Claude Code, the instructions part has a home: a plain-text file the agent reads at the start of every session.

That file is your `CLAUDE.md`. Think of it as the agent's standing brief.

This article is about what goes in it — and what it cannot do on its own.

---

> **A note on tools:** This article is written specifically for Claude Code and Claude models used inside VS Code or a similar harness. If you are using a different AI environment, the concept still applies — you may call the file something else (`AGENTS.md` is a common name in other coding tools), or configure rules through a different mechanism, such as the instructions field of a Microsoft Copilot Studio agent. The underlying logic is the same: you brief the AI on how it should behave before it starts work. Check with your IT or AI team on how this translates to your specific setup.

---

## What CLAUDE.md Actually Is

At the start of every session, Claude Code loads your project's `CLAUDE.md` file into the AI's working context.

Think of it as the briefing document you hand a new team member on their first day.

Before they touch a single file, they read:

- What this project is
- What they are allowed to do — and not allowed to do
- Where things live
- What "done well" looks like here

Your `CLAUDE.md` does exactly that — for AI.

**What it is not:**

- It is not code
- It is not a settings panel
- It is not technical

It is plain text. You write it in plain language. You can read it, update it, and version-control it alongside everything else in your project.

And because it sits in your project folder — not in a cloud profile or a vendor system — *you* own it.

---

## Why This Changes Everything for Accounting

In most AI workflows, especially when you are just starting out, every session starts from zero.

You open a chat. You explain the context. You remind the AI what not to do. You re-establish the rules. And then — maybe — you get consistent output.

That is exhausting. And it is not auditable.

With a `CLAUDE.md`, the rules are written once. They load into every session in that project. You stop re-explaining and start governing.

| Without CLAUDE.md | With CLAUDE.md |
|---|---|
| Explain context every session | Context loads automatically |
| Remind AI not to guess | Rule stated from the start |
| Hope for consistent output | Expected behavior is written down and repeatable |
| Hard to document what AI did | AI works from documented rules |
| Difficult to get colleague to replicate | Anyone can open the project and follow the same rules |

That last row matters more than it sounds. An auditor — or your manager — can read your `CLAUDE.md` and see the rules the AI was given for a workflow. That is governance documentation of the *intended* rules. Evidence of what actually happened comes from somewhere else: the outputs, the logs, the version history, and the review trail.

---

## Anatomy of a CLAUDE.md for Accounting

Let us walk through a real working example — built for accounting workflows and available in the [PythonMuse workflow kit](https://github.com/PythonMuse/pythonmuse-workflow-kit/blob/main/CLAUDE.md).

The kit's full file has grown since this article was first published. It now also includes accounting-specific rules, a data masking table, folder permissions, and a status-tracking template. The five sections below are the core, quoted from the kit.

![Anatomy of a CLAUDE.md](./visuals/17b_anatomy.png)
*Figure: The five sections of an accounting-ready CLAUDE.md and what each one does.*

### Role

```
## Role

You are a co-pilot for an accounting professional. Your job is to assist
with data analysis, reconciliation, and reporting workflows -- not to make decisions.
```

This is the most underrated line in the entire file.

"Not to make decisions" is not a polite disclaimer. It is a governance rule.

It tells Claude that every judgment call — materiality, account mapping, exception treatment — belongs to you. Claude provides analysis. You decide what to do with it.

This difference matters enormously in regulated environments where professional sign-off is required.

---

### Rules

```
## Rules

1. Never process raw sensitive data. If the user provides unmasked names, SSNs,
   bank account numbers, tax IDs, or account numbers, stop and ask for a
   masked version.
2. Always read plan.md first. Before starting any work, read plan.md to understand
   the objective, rules, and steps.
3. Propose before executing. Before processing data, describe your plan and wait
   for approval.
4. Save all outputs. Write results to the /outputs folder with dated filenames
   (YYYY-MM-DD_DescriptiveName_v1).
5. Update status. After completing a milestone, update status_update.md using
   the structured template below.
6. Do not guess. If something is unclear, ask. Do not assume materiality thresholds,
   account mappings, or business rules.
7. Keep it reproducible. Every step must be documented well enough that someone
   else could repeat the process and get the same result.
```

These seven rules represent the core of what most accounting workflows need.

A few are worth calling out specifically:

**Rule 1 — Data masking:** This rule is the reminder, not the defense. It tells Claude what you expect, and Claude will usually honor it. The defense is the kit's masking gate: a small script that Claude Code runs automatically before every command the AI tries to run, which blocks any script that reads data without the masking step. More on that in [What CLAUDE.md Can't Do](#what-claudemd-cant-do) below. Keep the rule anyway, and make it explicit and unconditional. A reminder and a control together are stronger than either alone.

**Rule 3 — Propose before executing:** This is the "approval gate" that separates a governed AI workflow from an autonomous one. You review the plan before Claude acts. This is not bureaucracy — it is the same principle as a preparer/reviewer workflow in your close process. As written, it is a request. The version Claude cannot skip is Claude Code's permission prompt, which can require your approval before the AI runs a command or edits a file.

**Rule 6 — Do not guess:** This is where most AI workflows fail silently. Without this rule, Claude will make reasonable-sounding assumptions about account mappings, rounding, timing differences — and document none of them. With this rule, unclear items surface before they become errors in your output.

---

### Data Locations

```
## Data Locations

| Location             | Purpose                        |
|----------------------|--------------------------------|
| /data/raw/           | Raw inputs -- read only        |
| /data/processed/     | Cleaned / intermediate data    |
| /src/                | Scripts                        |
| /outputs/            | Results and reports            |
| /evidence/run-logs/  | Audit evidence                 |
```

This section maps the folder structure so Claude always knows where to look and where to write.

It also states the separation of raw and processed data — a principle every accountant already understands from working with source documents vs. workpapers.

Notice `/evidence/run-logs/`. This is where Claude writes notes on what it did during each session. Treat those notes as self-reported: useful, but written by the same AI whose work you are reviewing. Combined with version control and your own tie-outs, they become part of a trail you can actually test. [From AI Answers to Audit Trails](../32-from-ai-answers-to-audit-trails/README.md) shows how to build that kind of evidence.

---

### Skills

```
## Skills

If the user asks you to use a skill, read the SKILL.md file in the relevant
/skills/ folder and follow it exactly.
```

This connects your `CLAUDE.md` to the skills system covered in [The Power of Skills and Agents](../17-skills-and-agents-for-accountants/README.md). When you say "run the bank reconciliation skill," Claude finds the right file, reads the instructions, and executes them consistently.

Skills are your reusable logic. `CLAUDE.md` is what tells Claude to use them — and use them exactly as written.

---

### Tone

```
## Tone

- Clear, concise, and professional
- Suitable for workpaper documentation
- No speculation or dramatic language
```

Do not underestimate this section. Without it, AI output defaults to the tone of a consultant selling a project — expansive, hedged, full of qualifiers.

"Suitable for workpaper documentation" is a precise instruction. It tells Claude the output may end up in a file that someone reviews, signs off on, or audits. That changes word choice, structure, and what gets left out.

---

## What CLAUDE.md Can't Do

Here is the honest part. Your `CLAUDE.md` is a brief, not a lock.

The instructions sit in the AI's working context — the information it holds in mind while it works. Claude usually follows them, and the clearer they are, the more reliably it does. But nothing in the file forces it to. Anthropic's own documentation says so directly: Claude treats `CLAUDE.md` as context, not enforced configuration.

That matters in three situations:

- **Long sessions.** In a long session, a rule competes with everything else the AI is holding in mind, and its grip can loosen. (Claude Code re-reads the project's `CLAUDE.md` after it compacts a long conversation, which helps.) [Why Claude "Forgets"](../08-why-claude-forgets/README.md) explains what is going on.
- **Instructions hidden in documents.** A vendor invoice or an email can contain text written to look like an instruction. A rule in your brief does not reliably beat a cleverly worded one in the data. [When the Invoice Starts Giving Orders](../37-when-the-invoice-gives-orders/README.md) covers this risk.
- **Plain mistakes.** A well-briefed new hire still makes them. So does a well-briefed AI.

So the real boundary sits somewhere else:

- **Permissions:** settings that decide which commands the AI may run and which files it may read or edit. Claude Code applies them whatever the AI decides.
- **Hooks:** small scripts that run automatically before an action and can block it.
- **Data access:** data that never enters the project cannot leak from it.
- **A reviewer:** a person who approves the work before it counts.

The workflow kit shows what that looks like in practice. Next to its `CLAUDE.md`, a [settings file](https://github.com/PythonMuse/pythonmuse-workflow-kit/blob/main/.claude/settings.json) tells Claude Code to run a [masking gate](https://github.com/PythonMuse/pythonmuse-workflow-kit/blob/main/src/data_masking_gate.py) before every command the AI tries to run. If a script reads data and does not use the kit's masking module, the gate blocks it outright. If the script does mask, Claude Code still stops and asks you to approve the run. The gate is a simple text check — it confirms the masking step is present, not that the masking worked — which is exactly why a person still approves.

![Asked To vs. Prevented From](../17-skills-and-agents-for-accountants/visuals/17_instruct_vs_enforce.png)
*Figure: The brief asks. The setup prevents. A well-run AI workflow uses both.*

Think of it the way you think about internal controls. Your `CLAUDE.md` is the policy manual. Permissions and hooks are the system access controls. The reviewer is the sign-off. You would not rely on the policy manual alone for cash disbursements. Do not rely on it alone here either.

---

## How to Write Your First CLAUDE.md

You do not need to write it from scratch.

Start with the [workflow kit template](https://github.com/PythonMuse/pythonmuse-workflow-kit/blob/main/CLAUDE.md) and adapt it to your workflow.

Here is a practical approach:

**Step 1 — Copy the template.** Create a `CLAUDE.md` file at the root of your project folder. Paste in the template as a starting point.

**Step 2 — Adjust the Role section.** Make it specific to your workflow. *"You are assisting with the monthly close process for an entity with US GAAP reporting requirements."* The more specific, the better.

**Step 3 — Add your top 3 non-negotiables.** Every accounting environment has rules that cannot be broken — data never leaves the approved environment, source files are never modified, certain accounts require management sign-off. Add these explicitly. Do not assume Claude will infer them. Then ask which of them are too important to leave as a request, and back those up with a permission setting, a hook, or a review step.

**Step 4 — Set your data locations.** Match the folder structure of your actual project. If you do not have one yet, use this as the moment to design it intentionally.

**Step 5 — Run one real task.** Open a project with your new `CLAUDE.md` and run something simple — a file check, a data summary, a quick reconciliation. Watch how Claude's behavior differs when it reads the rules first.

![How to Start](./visuals/17b_how_to_start.png)
*Figure: Five steps to your first working CLAUDE.md.*

---

## CLAUDE.md as Living Governance Documentation

Here is the part that surprises most accounting professionals when they first see it.

Your `CLAUDE.md` is also a governance artifact.

When a manager asks *"what rules was the AI working under for this reconciliation?"*, the answer is not buried in a chat log. It is in a plain-text file, version-controlled alongside the work, readable by anyone with access to the project. What the AI actually did is in the outputs, the logs, and the version history right next to it.

When a colleague needs to replicate the process, they do not need to reconstruct your thinking. They open the project, read the `CLAUDE.md`, and the rules are already there.

And when the rules need to change — a new data masking requirement, an updated materiality threshold, a new approval step — you update the file, commit the change, and every future session starts with the new rules. The old version remains in git history.

![CLAUDE.md as Governance](./visuals/17b_governance.png)
*Figure: CLAUDE.md sits at the center of a governed AI accounting workflow — connecting rules, skills, and audit evidence.*

---

## What to Add as You Go

Your first `CLAUDE.md` will be simple. That is correct.

You will add to it when:

- An exception occurs that the AI handled wrong — add a rule
- A new skill gets built — add a reference to it in the Skills section
- A reviewer asks a question you cannot easily answer from the output — add a logging or documentation rule
- Your data structure changes — update Data Locations

And sometimes you will move a rule *out* of it: when a rule matters too much to be a request, turn it into a permission setting or a hook, and keep the sentence in `CLAUDE.md` as the reminder.

The file gets better every time you use it. That is the same principle as the living documentation loop in [The Power of Skills and Agents](../17-skills-and-agents-for-accountants/README.md).

---

## Final Thought

There is a version of AI in accounting where every session is a fresh conversation — no memory, no rules, no constraints. You get an answer. You move on.

And then there is a version where AI operates inside a project that knows what it is supposed to do, what it is not allowed to do, and how to document what it did.

That second version is auditable. It is repeatable. It is defensible.

Your `CLAUDE.md` is where that second version starts. The permissions, hooks, and reviewer around it are what make it hold.

---

*Related: [The Power of Skills and Agents](../17-skills-and-agents-for-accountants/) | [When One Agent Is Not Enough](../19-multi-agent-orchestration/README.md) | [When to Trust AI to Run Your Accounting Workflows](../12-audit-ready-ai-workflows/) | [AI Governance for Controllers](../07-ai-governance-for-controllers/) | [How to Use AI Without Sending the Wrong Data](../06-safe-ai-data-workflows/) | [PythonMuse Workflow Kit](https://github.com/PythonMuse/pythonmuse-workflow-kit) | [Metadata Is the Label Maker Your AI Workflow Needs](../31-metadata-is-the-label-maker/README.md) | [Don't Just Prompt AI. ONBOARD It.](../35-onboard-ai-workflows/README.md)*

*© 2026 PythonMuse LLC. Content licensed under [CC BY-NC-SA 4.0](../../LICENSE); code licensed under [MIT](../../LICENSE-CODE).*
