# How Accountants Learn AI -- From Excel Shortcuts to AI Workflows

*The same way we learned Excel: by experimenting, observing, building small workflows, and learning from each other.*

---

**By Svetlana Toohey**
*Published March 2026*
*Updated December 2026*

![How Accountants Learn AI](./visuals/09_visual_front.png)

There was a time -- not that long ago -- when Excel felt overwhelming.

For some of us, that was 20+ years ago. For others, maybe 10. But we all remember it.

No one sat us down and said: "Here is everything you need to know about Excel."

That is not how we learned.

We learned by watching someone faster than us and asking "How did you do that?" We learned by copying formulas, breaking things, and finding shortcuts that made us feel like magicians.

And over time, Excel became second nature. Then it became expected. Then it became non-negotiable.

AI is in that exact same moment right now.

---

## The Training Landscape: A Reality Check

When I first wrote this article, I researched what training was available in the U.S. market. Here is what I found at the time (March 2026):

| Category | Estimated Courses Available (March 2026) |
|----------|-----------------------------|
| Excel courses | ~3,500 -- 5,000 |
| AI courses (general) | ~2,000 -- 3,500 |
| AI for accounting | Less than 150 |

![AI Training Gap for Accountants](./visuals/09_training_gap.png)
*Figure: Estimates from my research at original publication (March 2026). AI training exists and is growing fast. But almost none of it was built for how accountants actually work.*

These numbers are a snapshot, and the AI side has kept growing since. Treat them as a point in time, not a current count. The pattern is what matters: AI training is plentiful, but most of it is not designed for how we work in accounting.

There is no structured path like Excel had. No progression tied to real workflows. No focus on auditability, controls, or reproducibility.

---

## The Gap -- and the Opportunity

Excel evolved into something structured over time:

- Beginner: formulas and basic functions
- Intermediate: lookups, pivot tables, conditional logic
- Advanced: Power Query, dashboards, data models
- Expert: VBA, automation, integration

Clear expectations. Clear growth. Everyone knew what "good" looked like at each level.

AI training today looks more like:

- "What is ChatGPT?"
- "Write better prompts"
- "Build an app"

![Excel Had a Ladder. AI Training Has Topics.](./visuals/09_learning_path.png)
*Figure: Excel learning grew into a clear progression. Most AI training is still a set of disconnected topics.*

Useful content -- but disconnected from bank reconciliations, variance analysis, audit support, and financial reporting. Disconnected from the real work we do every day.

That disconnect is the gap. And it is also the opportunity.

---

## So How Do We Learn AI?

The same way we learned Excel.

Not by waiting for the perfect course. Not by sitting through a generic webinar.

By experimenting. By observing. By building small workflows. By learning from each other.

What follows is a practical map of what "learning AI" actually means for accountants -- each topic with a deeper companion resource you can explore.

---

## What "Learning AI" Actually Means for Accountants

### 1. Working With AI -- Not Just Prompting It

AI is not Google.

When you use AI effectively, you give context, refine instructions, review outputs, and iterate. Think of it like reviewing a staff accountant's work. The first draft is rarely the final answer. Your job is to direct, verify, and refine.

The difference between a useless AI response and an audit-ready one is not a better "prompt trick." It is the same thing that separates a vague email from a clear engagement letter: specificity.

For a deep dive with practical prompt progression examples -- including bank reconciliation and variance analysis walkthroughs: **[Working With AI](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/01-working-with-ai)**

---

### 2. Why Markdown Matters

Markdown gives you structure, repeatability, and clarity. It replaces scattered notes with organized logic.

My opinion: move as much as you can to Markdown. It is plain text with light structure (headings, lists, tables), which AI tools read easily and produce naturally. Your notes, instructions, and checklists become something both you and the AI can follow the same way every time.

And here is a practical tip -- if you work with many PDFs, one of the first useful skills you should build is converting a specific PDF report to Markdown. That PDF becomes interactive with AI. More importantly, you may not need to convert all of it. Often you only need specific sections, which saves tokens and produces better results. [The PDF Token Trap](../16-pdf-token-trap/) walks through exactly this.

For Markdown syntax, accounting-specific templates (workpapers, close checklists), and a cheatsheet: **[Markdown for Accountants](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/02-markdown-for-accountants)**

---

### 3. Why Python -- Without the Intimidation

You do not need to become a developer.

Python is valuable because it is readable, transparent, and audit-friendly. You do not need to write it from scratch. You need to understand what it is doing.

Compare to Excel -- you do not necessarily need to understand every nested formula, but you are able to follow the logic when you break it into chunks. The same applies to Python. Trust me -- I am not a developer, and I can follow the logic. That is all due to the amazing people who have contributed to open-source libraries that we will discuss further.

If the word "script" itself feels intimidating, start with [What the Heck Is a Script?](../25-what-the-heck-is-a-script/)

For line-by-line annotated scripts, sample accounting data, and a library guide: **[Python Without Intimidation](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/03-python-without-intimidation)**

---

### 4. VS Code -- Your AI Workspace

Think of VS Code as "Windows Explorer for your AI workflows."

It is where files live, logic runs, and outputs are stored. It is free, maintained by Microsoft, and one of the most widely used environments for working with AI co-pilots. For accountants, it is not about writing code -- it is about having a single organized workspace for your AI projects.

For setup guidance, recommended extensions, and a first-15-minutes walkthrough: **[VS Code as Your Workspace](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/04-vscode-as-workspace)**

Before you install anything on a work laptop, read [Getting the Right Tools Installed](../03-getting-the-right-tools-installed/) for how to bring IT along. When you start adding extensions, [Visual Studio Code Extensions for Accountants](../27-vscode-extensions-for-accountants/) covers how to vet them.

> **A note on tools:** VS Code is used here because it's the free, widely adopted standard — but the "one workspace for files and AI" concept applies to any AI coding harness your organization has approved, such as ChatGPT with Codex or Gemini with Antigravity. Pick the one your IT team supports and apply the same thinking.

---

### 5. Understanding AI Permissions

AI tools may access files, execute code, and process data. You must understand what is happening and where your data goes.

This matters more now than when this article was first published. Many co-pilots no longer just suggest text. **Agentic** co-pilots can act: open files in your project folder, run a script, and edit a file. Most of them ask permission before they edit a file or run a command, and organizations can set policies that individual users cannot override. Keep those permission prompts on while you learn.

There is also a difference worth knowing early. Writing "never touch payroll files" in your project instructions *asks* the co-pilot to behave. A permission setting your IT team controls *prevents* it. [Your First CLAUDE.md: How Accountants Brief the Agent](../17b-your-first-claude-md/) explains the difference.

This is where accountants naturally excel (no pun intended). We already think about data access controls, segregation of duties, and information boundaries. The same framework applies to AI tools. You just need to apply it. [AI in Accounting Isn't Just About Efficiency -- It's About Control](../13-zero-trust-ai-accounting/) takes this further.

For a local-vs-cloud checklist and an AI permission audit template: **[AI Permissions](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/05-ai-permissions)**

---

### 6. Hooks -- Your Control Layer

Hooks are simple checks that run automatically before or after an AI action. "Do not process unless data is masked." "Warn before modifying raw data." "Log every file change."

This is how you integrate internal controls into AI workflows. The same maker-checker, approval-before-posting discipline you already use for journal entries and payments -- applied to AI.

Hooks are the name Claude Code uses, and the framework's examples are written for it. Other harnesses offer similar controls under different names. The idea to carry over is the same: a check that runs every time, whether or not anyone remembers to ask for it.

For hook examples, a configuration walkthrough, and a design worksheet: **[Hooks as Controls](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/06-hooks-as-controls)**

---

### 7. The Canary Concept

A simple control -- a known-answer test embedded in your project files. At the start of every session, ask: "What is the canary?" Correct answer means the environment is working. Wrong answer means something is off.

This one you can have a lot of fun with. Come up with the silliest question or the silliest answer and leave an easter egg in your workflow. It is your project -- make it yours.

For setup instructions, test prompts, and troubleshooting guidance: **[Canary Concept](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/07-canary-concept)**

---

### 8. Project Hygiene 

Structure your work: plan.md, status_update.md, backlog.md, organized folders. You manage AI like a team member -- with clear scope, tracked progress, and organized deliverables.

This is what separates a chaotic AI experiment from a reliable AI workflow. Three Markdown files and a folder structure. That is it.

Why it works: an AI tool does not remember your last session. These files are its memory. [Why Claude "Forgets"](../08-why-claude-forgets/) explains the problem and the fix: an instruction file the AI reads at the start of every session.

For complete examples (a realistic bank reconciliation project in three sessions), ready-to-copy templates, and folder scaffolding: **[Project Hygiene](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/08-project-hygiene)**

---

## The Practical Skills

Beyond the mindset, there are specific practical skills that make AI work in accounting.

### Structuring Your Data: Raw vs Processed vs Output

One of the first things we learned in accounting: never overwrite source data. Apply the same discipline here.

```
data/
  raw/         Source of truth (never modify)
  processed/   Cleaned, transformed
  outputs/     Final reports
```

This creates auditability, reproducibility, and traceability -- the same values we build into every financial process.

For data pipeline walkthroughs and a project folder scaffold: **[Data Structure](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/09-data-structure)**

---

### Excel vs CSV: A Small Decision with Big Impact

Before working with AI, ask: "Is this Excel or CSV?"

CSV is simple, fast, and AI-friendly. Excel is complex, formatted, and requires more processing. The choice affects which Python libraries you need, how many errors you will encounter, and how much it costs in token usage.

Clean CSV = lower cost + better results. Use CSV for processing, Excel for presentation.

Two companion reads: ["AI Can't Work With Our Excel Files"... or Can It?](../15-ai-and-excel-files/) and [AI Didn't Break Your Numbers. Excel Did.](../24-excel-number-trap/), which covers what Excel silently does to account numbers and leading zeros.

For a conversion script, formatting best practices, and sample data: **[Excel vs CSV](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/10-excel-vs-csv)**

---

### Python Libraries: Your Toolkit

Start with the problem, not the library.

| Library | What It Does |
|---------|-------------|
| pandas | Data analysis -- your programmable spreadsheet |
| pdfplumber | Extract data from PDFs (enormous for accounting) |
| matplotlib / plotly | Charts and visualizations |
| openpyxl | Read and write Excel files |
| sqlalchemy / pyodbc | Database connections |

For detailed descriptions, install instructions, and quick examples: **[Python Libraries](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/blob/main/03-python-without-intimidation/libraries.md)**. For the full article: [Python Libraries for Accountants: Skills You Teach Your Code](../28-python-libraries-for-accountants/).

---

### Git -- Your Audit Trail

Git is not just for developers. It is the most powerful audit trail tool you have never used.

| Git | Accounting |
|-----|-----------|
| Commit | Journal entry |
| History | Audit trail |
| Branch | Scenario / what-if |
| Pull request | Review and approval |
| Revert | Correcting entry |

This supports the change-management controls auditors already look for: who changed what, when, why, and who approved it.

For the full analogy, a first-repo walkthrough, and a .gitignore template: **[Git for Accountants](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/11-git-for-accountants)**. For the six-part series: [Version Control for Accountants in the AI Era](../20-version-control-for-accountants/).

---

### Working with IT: SQL Access

Instead of manual exports every month, ask for read-only SQL access. The data flow becomes: SQL to Python to DataFrame to output. No manual steps. Repeatable every time.

A DataFrame is simply an Excel table, but programmable and repeatable.

How to frame the request: "Read-only access for analysis. No system impact."

For SQL query patterns, a sample IT request email, and a Python example: **[SQL Access](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/12-sql-access)**

---

### What Most People Miss: Skills, Agents, and Models

**Skills** are reusable logic -- like Excel macros for AI workflows. A bank reconciliation skill. A variance analysis skill. Define it once, use it every time.

**Agents** are AI interns that follow instructions. Give them clear scope, review their work, and expand their responsibilities as they prove reliable.

**Models** -- choose based on need. Reasoning models for complex analysis. Fast models for summaries and formatting. For sensitive data, what matters is less the model than where it runs: use only models available under your company's approved plan or deployment (see [If the Data Can't Leave, Bring the Model In](../41-bring-the-model-in/)). Once that choice sits inside a repeating workflow it stops being a preference and becomes a control -- see [Model Selection Is an Accounting Control](../36-model-selection-is-a-control/README.md).

For skill templates, a model selection guide, and agent best practices: **[Skills, Agents, and Models](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/tree/main/13-skills-agents-models)**. To see them in practice: [The Power of Skills and Agents](../17-skills-and-agents-for-accountants/) and, once one agent is not enough, [Orchestrating AI Workflows in Accounting](../19-multi-agent-orchestration/).

---

### Where the Framework Has Grown

The companion framework did not stop at these topics. Since this article was first published, it has added sections on the AI work harness, validation and evidence, configuration literacy, and routines. Browse the full list in the **[PythonMuse AI Accounting Framework](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework)**.

---

## A Personal Note

I will be honest.

I have never enjoyed doing accounting work more than I do right now.

Not because the work changed. But because I can explore ideas faster. I can test workflows. I can build solutions. The grunt work can be delegated (and still reviewed), and all the fun strategic and analytical thinking stays with me.

It brought back something we do not talk about enough in this profession: curiosity, creativity, and that "aha" moment we had when we first learned Excel.

---

## Bringing It All Together

AI is not replacing Excel. It is the next layer.

And just like Excel, it feels uncomfortable at first. It looks overwhelming. It seems like a lot.

Until one day, you cannot imagine working without it.

---

## The PythonMuse Mission

This is not about more AI tools.

This is about structured workflows, controls, and audit-ready processes. The same values that define good accounting -- applied to the most powerful technology of our generation.

---

## Help Build This With Me

We did not learn Excel alone. We will not learn AI alone either.

If you are experimenting, contribute: use cases, workflows, ideas. The [PythonMuse AI Accounting Framework](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework) is open to contributors of all experience levels. You do not need to be a developer. See the [Contributing Guide](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework/blob/main/CONTRIBUTING.md) to get started.

This is how we shape the future of accounting.

---

## Final Thought

Excel made us efficient.

AI -- when done right -- makes us system builders.

---

*Related: [Why Claude "Forgets"](../08-why-claude-forgets/) | [Safe AI Data Workflows](../06-safe-ai-data-workflows/) | [AI Governance for Controllers](../07-ai-governance-for-controllers/) | [Reproducible Accounting](../05-reproducible-accounting/) | [A Year of AI in Accounting](../48-year-of-ai-in-accounting/)*
*Related: [Getting the Right Tools Installed](../03-getting-the-right-tools-installed/) | [Why Claude "Forgets"](../08-why-claude-forgets/) | [Your First CLAUDE.md](../17b-your-first-claude-md/) | [The Power of Skills and Agents](../17-skills-and-agents-for-accountants/) | [Python Libraries for Accountants](../28-python-libraries-for-accountants/) | [Version Control for Accountants in the AI Era](../20-version-control-for-accountants/) | [Safe AI Data Workflows](../06-safe-ai-data-workflows/) | [AI Governance for Controllers](../07-ai-governance-for-controllers/)*

*Companion repository: [PythonMuse AI Accounting Framework](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework)*

*© 2026 PythonMuse LLC. Content licensed under [CC BY-NC-SA 4.0](../../LICENSE); code licensed under [MIT](../../LICENSE-CODE).*
