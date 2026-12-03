# The Power of Skills and Agents: How Accountants Actually Use AI

*From asking AI questions to building systems that do the work*

---

**PythonMuse LLC**
*Published April 2026*
*Updated December 2026*

![Skills and Agents for Accountants](./visuals/17_visual_front.png)

There was a time when learning Excel meant memorizing formulas.

Then one day, something clicked.

You stopped thinking about formulas... and started thinking about workflows.

AI is at that same moment right now for accounting.

Most conversations today are still happening at the "prompt" level. Ask a question. Get an answer. Maybe copy and paste it into Excel.

That is not where the real power is.

The real shift happens when you stop using AI... and start building with it.

---

> **A note on tools:** Everything in this article is based on how I work personally — using Claude as my AI model inside Visual Studio Code as my harness. But the concepts here — skills, agents, structured workflows — apply to whatever AI model and environment your organization has approved. Different organizations use different tools, just like we all run different versions of Excel. The underlying logic is the same; the interface is different. If you are unsure how to translate these ideas to your specific environment, drop me a comment and we will work through it together — or ask your AI team to read this article and explain how the same concepts apply to your setup.

---

## The Missing Piece: A Harness for AI

Before we talk about skills and agents, we need to talk about structure.

Because AI on its own is just a very smart co-pilot.

But AI inside a structured workspace becomes something completely different.

Think of tools like Visual Studio Code not as "coding environments" but as a **harness** you bolt onto your existing accounting workflows.

- Your folder structure becomes your control system
- Your files become your data boundaries
- Your instructions become repeatable logic

Instead of sending files into a black box, you bring AI into your environment — with rules.

And that is where skills and agents come in.

---

## Start Simple: Bank Reconciliation (Before AI)

Let's ground this in something every accountant understands.

A typical manual bank reconciliation might look like this:

1. Download bank statement (often PDF)
2. Export GL detail from accounting system (Excel or CSV)
3. Convert PDF to a usable format (manual or semi-manual)
4. Match transactions line by line
5. Investigate differences
6. Build reconciliation output in Excel

Even in a well-run system, there is still manual cleanup, repetitive logic, risk of inconsistency, and heavy time investment.

Now let's rebuild this using AI — but the right way.

---

## Skills: Your Reusable Accounting Intelligence

A skill is not just a prompt.

It is a documented, structured instruction that teaches AI how to perform a task — consistently.

**Think of skills as your standard operating procedures, written for AI.**

![Skills vs Agents — Explained for Accountants](./visuals/17_skills_vs_agents.png)
*Figure: Skills are the tools. The agent is the controller of how those tools get used.*

Instead of one big "do my bank rec" request, you break it into reusable pieces:

**1. Bank Statement Extraction Skill**
- How to interpret PDF or CSV bank data
- How to standardize dates, amounts, and descriptions
- How to handle odd formats such as check numbers with embedded text

**2. GL Data Preparation Skill**
- Which fields matter
- How to normalize formatting
- How to handle duplicates or grouped transactions

**3. Matching Logic Skill**
- Rules for matching transactions
- Tolerance thresholds
- Handling timing differences

**4. Reconciliation Output Skill**
- Standard column structure
- Formatting rules and naming conventions
- Versioning — never overwrite prior work

### Why This Changes Everything

You are no longer doing a task. You are building components.

- That bank extraction skill? Reusable for cash reporting.
- That GL cleanup skill? Reusable for variance analysis.
- That Excel output skill? Reusable across everything.

You build it once. You reuse it everywhere.

---

## Agents: The Controller of the Process

If skills are the tools, the agent is what uses them.

So what exactly makes up an agent? It is not a single file, and it is not a single product. An agent is the AI model, plus its instructions, the skills it can call, the tools it is allowed to use, and the runtime it acts in (the software environment, such as Claude Code inside VS Code, that actually carries out its actions). Change any one of those and you have changed the agent.

An agent is responsible for:

- Choosing which skills to use, and in what order
- Following the rules it has been given
- Working inside the boundaries its environment sets

And this is where accounting gets really interesting — because agents are not just about automation. **They are about control.**

### Where the Control Actually Lives

In accounting, we do not just care about getting the answer. We care about accuracy, completeness, auditability, and data security.

An agent can be part of that control layer. But the control does not come from the AI promising to behave. It comes from how you set up the environment it works in. So it helps to sort your rules into two groups.

**Rules the agent is asked to follow (instructions):**

- Always create versioned outputs
- Propose a plan and wait for approval before processing data
- Ask before touching anything sensitive
- Log the actions it takes

**Rules the setup prevents it from breaking (enforcement):**

- Which files and folders it can reach at all
- Permission settings, for example a rule that blocks edits to original source files
- Hooks: small automatic checks that run before an action, for example one that blocks any script that reads data without masking it first
- Human approval before anything becomes final

You already know this difference. A policy memo that says "do not approve your own journal entries" is an instruction. An accounting system that will not let the preparer approve the entry they posted is a control. Good teams use both, and never mistake one for the other.

![Asked To vs. Prevented From](./visuals/17_instruct_vs_enforce.png)
*Figure: An instruction is a request. A control is a boundary. A well-run AI workflow uses both.*

**In practice, the instructions live in a file.**

Think of it as the agent's standing brief — often called an `AGENT.md` or `AGENTS.md`. It is a plain-text document that tells the AI how to behave inside your workflow: the rules, the boundaries, the context. Written in plain language, the same way you would write a memo to a new team member.

> **If you are working with Claude models specifically:** this file is your `CLAUDE.md`. It sits at the root of your project folder, and Claude Code reads it at the start of every session. Your `CLAUDE.md` serves as the agent's brief, not the agent itself: a document you can read, update, and version-control like everything else in your workflow. Anthropic's own documentation is plain about the limit: Claude treats `CLAUDE.md` as context, not enforced configuration. To block an action whatever the AI decides, you use settings and hooks.
>
> The concept is universal. The filename is Claude-specific (Claude Code can also read an `AGENTS.md` file, the name several other coding tools use). Same idea, different tools.
>
> A working example built for accounting workflows: [pythonmuse-workflow-kit/CLAUDE.md](https://github.com/PythonMuse/pythonmuse-workflow-kit/blob/main/CLAUDE.md). The same kit shows the enforcement side as well: a hook in its [settings file](https://github.com/PythonMuse/pythonmuse-workflow-kit/blob/main/.claude/settings.json) runs a [masking gate](https://github.com/PythonMuse/pythonmuse-workflow-kit/blob/main/src/data_masking_gate.py) before every command the AI tries to run. Scripts that read data without the masking step are blocked; scripts that do mask still wait for your approval.

This is not "AI doing work."

This is AI operating inside a control framework.

![Bank Reconciliation: Before vs After](./visuals/17_bank_rec_before_after.png)
*Figure: Same data. Completely different workflow — with the harness providing the structure that holds it all together.*

---

## The Subtle but Critical Shift

| Without Structure | With Skills and Agents |
|---|---|
| AI is a tool you occasionally use | AI becomes part of your workflow system |
| One-off prompts | Reusable, documented logic |
| Inconsistent outputs | Controlled, versioned results |
| Experimentation | Transformation |

---

## Your Skills Become Living Documentation

Here is where things fundamentally change.

Documenting skills does something powerful beyond teaching AI. It creates clarity for your team.

Instead of static SOPs that go stale on a shared drive, you now have living documentation that:

- Improves every time you use it
- Captures real-world exceptions as they happen
- Reflects how work is actually done — not how it was done when someone wrote a policy document three years ago

And because you are working in a structured, version-controlled environment:

- Every change can be reviewed
- Every version can be tracked
- Every mistake can be reversed

That last point matters more than it sounds. When you know you can revert, you stop being afraid to improve your process. You can experiment safely.

![From SOPs to Living Systems](./visuals/17_living_documentation.png)
*Figure: The continuous improvement loop — with version control as the safety net that makes it sustainable.*

---

## You Are the Designer, Not Just the Preparer

Reading all of this, you might be thinking: "This sounds powerful... but also like a lot to build."

Here is the truth:

**You are not writing most of it. AI is.**

Your role is to be the designer. You decide:

- What the skill should do
- What rules the agent should follow, and which ones the setup should enforce
- What "good" looks like in your process

Then you ask AI to create it.

### How It Actually Works in Practice

You do not start by writing a perfect skill. You start by saying something like:

*"Create a skill that explains how to reconcile a bank statement to GL, including how to handle check numbers with embedded text and timing differences."*

AI drafts it. Then you review it, adjust it, and add your nuances. Within minutes — you have a structured, reusable skill.

Then, when you run the process and encounter an exception, you do not stop and say "we should update the SOP." Because let's be honest — that rarely happens. SOPs go stale.

Instead, you simply say:

*"Update this skill based on what we just did — include how we handled that exception."*

AI updates it. You review. You approve. And just like that — your process evolves.

![You Are the Designer](./visuals/17_you_are_the_designer.png)
*Figure: Your role is to define the process, set the rules, and review the output. AI executes within that structure.*

---

## A Glimpse Into What Is Coming Next

This space is evolving fast. We are now starting to see early versions of:

- Scheduled workflows
- Recurring AI routines
- Trigger-based automation

Think about what that means for accounting:

- Daily cash reconciliation → runs automatically
- Monthly reports → prepared before you log in
- Exception reports → flagged proactively

These capabilities exist today. We now have a full working example:

**[AI That Runs Before You Log In →](../18-ai-runs-before-you-log-in/README.md)**

It walks through a complete scheduled daily dashboard — sample data, Python scripts, scheduling options, and governance checklist included.

If you have already used scheduled or recurring AI routines in your accounting work, I would love to hear what you built and how it is working. Drop a comment or reach out — this space is moving fast and the community's experience is genuinely valuable here.

---

## Final Thought: This Is How the Profession Evolves

AI in accounting is not about replacing people.

It is about elevating how we work.

The accountants who will thrive are not the ones who use AI occasionally. They are the ones who:

- Build structured workflows
- Define reusable skills
- Operate within controlled environments

That is the shift — from doing the work to designing how the work gets done.

And the great news: you do not need to be a developer to do this. You need to be a clear thinker who understands your process. That is already your job.

---

*Related: [Your First CLAUDE.md: How Accountants Brief the Agent](../17b-your-first-claude-md/README.md) | [When One Agent Is Not Enough](../19-multi-agent-orchestration/README.md) | [Stop Using One AI Like It Is Excel](../14-ai-team-for-accountants/) | [From One-Time Analysis to Repeatable Workflows](../11-one-time-to-repeatable-workflows/) | [When to Trust AI to Run Your Accounting Workflows](../12-audit-ready-ai-workflows/) | [The PDF Token Trap](../16-pdf-token-trap/) | [AI Governance for Controllers](../07-ai-governance-for-controllers/) | [AI Routines for Accountants](../30-ai-routines-for-accountants/) | [Metadata Is the Label Maker Your AI Workflow Needs](../31-metadata-is-the-label-maker/README.md) | [AI Helped Me Build It. AI Does Not Have to Run It.](../42-ai-helped-me-build-it/README.md)*

*© 2026 PythonMuse LLC. Content licensed under [CC BY-NC-SA 4.0](../../LICENSE); code licensed under [MIT](../../LICENSE-CODE).*
