# AI Governance for Controllers

*Turning AI policy into real controls inside the workspace where the work happens*

---

**By Svetlana Toohey**
*Published March 2026*
*Updated December 2026*

![AI Governance for Controllers](./visuals/07_visual_front.png)

> **A note on tools:** This article uses Claude Code in VS Code as the worked example, because that's the environment these governance controls were built and tested in. The framework applies to any AI co-pilot and harness (the software that runs the co-pilot on your files) your organization approves, whether that's OpenAI Codex, Google's Gemini CLI, GitHub Copilot, or Claude Code. The framework is written rules that constrain how AI operates on your data, reviewed and owned by the controller. Claude Code is the example here. The governance structure is the point.

Other PythonMuse articles cover [AI governance frameworks](../04-ai-governance-in-accounting/), [reproducible accounting workflows](../05-reproducible-accounting/), and [how to use AI without sending the wrong data](../06-safe-ai-data-workflows/). Those articles answer important questions. What are the rules? How should workflows be structured? What data stays local?

But if you are a controller trying to actually implement those ideas, a very practical question comes up almost immediately:

**Where do the controls actually live?**

Policies are written in documents. AI co-pilots live inside software environments like VS Code. And the bridge between those two worlds is rarely explained.

This is the gap many finance teams are running into right now. Controllers understand internal controls very well. We know how to document policies, define approvals, and build review processes. But when AI enters the picture, governance often stops at the policy stage. The operational system that actually enforces those rules is missing.

This article describes a practical approach to closing that gap.

---

## The Controller's Real Problem

When a finance team starts experimenting with an AI co-pilot inside its working environment, several control questions come up almost immediately:

- Which AI use cases are approved?
- What data is allowed to be analyzed?
- How do we prevent sensitive information from being exposed?
- How do we track changes to AI workflows?
- How do we maintain an audit trail of AI-assisted work?

Without a structure to manage these questions, AI governance becomes a static document rather than a functioning control system.

The challenge is not writing the policy. The challenge is putting it into operation.

---

## A Practical Approach: Governance Inside the Repository

One way to solve this is to place the governance framework directly inside the same environment where AI workflows are developed.

Instead of separating policy documents from the tools being used, the governance system itself can live inside the project repository that powers the AI workflows.

In practical terms, this means using:

- Markdown files for policies and documentation
- A register to track AI use cases and risk assessments
- Project settings that enforce guardrails
- Reusable AI "skills" to standardize workflows
- Version control to keep a change history

When structured properly, the repository becomes a living control system.

![From Policy to Operational Controls](./visuals/07_governance_flow.png)
*Figure: The governance flow from policy to evidence.*

The flow looks something like this:

**Policy → Use case register → Risk assessment → Controls and skills → Evidence and monitoring**

Controllers already understand this pattern. It mirrors how we manage other operational processes. It also tracks closely with the implementation roadmap from COSO (the Committee of Sponsoring Organizations of the Treadway Commission, the body behind the internal control framework most auditors use) in its [*Achieving Effective Internal Control Over Generative AI*](https://www.coso.org/generative-ai) (February 2026): govern, inventory, assess, design, implement, and monitor. What's new is that the control framework now sits right next to the technology that runs the workflow.

---

## What the Structure Looks Like

A simple starting structure might look like this:

```
finance-ai-governance/
  docs/              policy, data classification, control matrix
  inventory/         AI use case register
  assessments/       risk assessments
  skills/            approved AI workflows
  agents/            automated task orchestration
  evidence/          audit trail and outputs
  examples/          synthetic sample data only
  .claude/           enforced permission rules (Claude Code)
  CLAUDE.md          operating rules for Claude Code
  AGENTS.md          operating rules for Codex and compatible agents
  GEMINI.md          operating rules for Gemini CLI
```

![Controller Governance Repository Structure](./visuals/07_repo_architecture.png)
*Figure: Repository structure as a controller governance system.*

Each component plays a role in the governance system:

- **docs/** contains the finance AI policy, the data classification rules, and the control matrix.
- **inventory/** maintains a register of approved AI use cases.
- **assessments/** holds a documented risk assessment for each approved use case.
- **skills/** stores reusable instructions that define how the co-pilot should perform a specific task.
- **agents/** can later orchestrate multiple skills to automate a larger workflow.
- **evidence/** keeps the documented output of every AI workflow run for controller review.
- **The rules files** (CLAUDE.md, AGENTS.md, GEMINI.md) give each AI tool the same written operating rules.
- **.claude/** holds the settings that block specific actions, such as reading payroll folders or editing the policy files.

When combined, these components turn governance from a document into a working system.

For practical examples of AI skills, agents, and Git workflows for accounting teams, see the [AI Accounting Framework](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework).

---

## Instruction vs. Enforcement

There is one difference in that structure that every controller should understand.

A **rules file** (CLAUDE.md, AGENTS.md, GEMINI.md) is an instruction. It tells the co-pilot what it should and should not do. The co-pilot reads it at the start of every session and generally follows it. But it is still an instruction to the model, and a model can misread or overlook an instruction.

A **permission setting** is enforcement. It stops the action before it happens, whatever the model decides. In the companion repository, `.claude/settings.json` denies the co-pilot any read access to payroll and credential files and any outbound web requests. It also blocks the co-pilot from editing the policy, register, assessment, skill, and agent files. Changes to those go through a person and a reviewed pull request.

![Instruction vs. Enforcement](./visuals/07_instructed_vs_enforced.png)
*Figure: Rules files instruct the co-pilot. Permission settings enforce the boundary.*

Controllers already know this difference. It is the same as the difference between a written policy that says "only AP approves vendor changes" and a system access control that makes it impossible for anyone else to do so. Both are useful. But only one of them would hold up if someone ignored the policy. Know which of your AI controls are which.

The [Your First CLAUDE.md](../17b-your-first-claude-md/) article goes deeper on writing the instruction side well.

> **Other harnesses, same idea:** Most agentic co-pilots now have both layers. OpenAI Codex pairs its AGENTS.md instructions with sandbox and approval settings in `config.toml`. Gemini CLI pairs GEMINI.md with tool allowlists and sandbox options in `.gemini/settings.json`. The names differ. The question for the controller is the same: which rules are only instructions, and which ones does the tool actually enforce? Check each tool's current documentation before relying on a setting.

---

## Start Small: One Use Case

One of the biggest mistakes organizations make with AI adoption is trying to implement everything at once.

A better approach is to begin with a single controlled use case.

For many finance teams, a good candidate might be bank reconciliation review. In that workflow:

- The use case is registered in the inventory.
- The use case is screened for inherent risk: what data it touches and what decisions it supports.
- The specific workflow that implements it is assessed for residual risk, after its controls.
- A skill is created to analyze the reconciliation data.
- The co-pilot helps identify reconciling items or draft variance explanations.
- A named reviewer signs off, and the output is saved as evidence.

The AI is not posting transactions or altering financial records. It is assisting analysis within a controlled boundary.

One detail matters more than it first appears. **An approval covers one version of the workflow.** If the input data, the logic, the tools, the AI model, or a customer contract in scope changes, the workflow is reassessed before it goes back into production use. Swapping the model is a change worth controlling (see [Model Selection Is an Accounting Control](../36-model-selection-is-a-control/)). So is a customer contract that restricts AI use (see [Your AI Workflow Was Approved. Did Anyone Read the Customer Contract?](../38-ai-workflow-customer-contract/)).

The companion repository includes this bank reconciliation use case end to end: the [risk assessment](https://github.com/PythonMuse/accounting_and_finance-ai-governance/blob/main/assessments/UC-001-bank-rec-risk.md), the [skill](https://github.com/PythonMuse/accounting_and_finance-ai-governance/blob/main/skills/bank-rec-review/SKILL.md), and a worked [evidence file](https://github.com/PythonMuse/accounting_and_finance-ai-governance/blob/main/evidence/testing/2026-05-30_UC-001_bank_rec_review_example.md).

Over time, additional workflows can be added once the governance structure is proven to work. This is the same incremental approach we use when rolling out any new process in accounting: start narrow, validate, then expand.

---

## Why This Matters

As AI tools become more common inside finance organizations, the real differentiator will not be who has access to the technology. It will be who can operate it responsibly.

COSO's generative AI guidance builds on the familiar Internal Control–Integrated Framework, its five components and 17 principles, and emphasizes governance, inventory, risk assessment, and monitoring. Those principles are essential, but they need an operational structure to support them.

By embedding governance directly into the working environment, finance teams can create a system where:

- Approved workflows are documented
- Risk assessments are linked to each use case
- AI instructions are standardized
- Sensitive actions are blocked, not just discouraged
- Outputs are retained as evidence
- Changes are reviewed before they take effect (see [Pull Requests Are Internal Controls](../20e-pull-requests-are-controls/))

In other words, the control framework evolves alongside the technology.

---

## A Practical Starting Point

To demonstrate this concept, I have built a companion starter repository that shows how a controller-led AI governance structure can be put into practice.

The repository includes:

- A sample finance AI policy and data classification rules
- A use case register with customer contract and version tracking
- A two-tier risk assessment: screen the use case, then assess the workflow
- A control matrix with owners, frequency, and evidence for each control
- Example AI skills for bank reconciliation review and variance analysis
- Agents that review new use case requests and monitor the governance artifacts
- Operating rules for Claude Code, Codex, Gemini CLI, GitHub Copilot, and Cursor
- An evidence and audit trail structure with worked examples

You can explore it here: [PythonMuse/accounting_and_finance-ai-governance](https://github.com/PythonMuse/accounting_and_finance-ai-governance)

These are meant as starting points. Every organization will need to adapt the structure to fit its own policies, risk appetite, and tools. But the core idea is the same: governance should live where the work happens.

---

## Final Thoughts

AI adoption in accounting does not start with automation. It starts with structure.

Controllers are uniquely positioned to lead this effort because we already understand how operational systems and internal controls must work together.

If we approach AI the same way we approach any other financial process, with inventory, governance, monitoring, and evidence, the technology becomes far less mysterious. It simply becomes another tool operating inside a well-designed control environment.

Once the structure is in place, the next question is how the rest of the team uses it day to day. [I Built the Workflow. Now How Does My Team Use It?](../46-team-ready-workflows/) picks up from there.

And that is where responsible AI adoption in finance truly begins.

---

*Related: [AI in Accounting Is Not the Wild West Anymore](../04-ai-governance-in-accounting/) | [Reproducible Accounting](../05-reproducible-accounting/) | [How to Use AI in Accounting Without Sending the Wrong Data](../06-safe-ai-data-workflows/) | [Your First CLAUDE.md](../17b-your-first-claude-md/) | [Pull Requests Are Internal Controls](../20e-pull-requests-are-controls/) | [When Copilot Is the Only Approved AI Tool](../33-copilot-only-approved-ai-tool/) | [Model Selection Is an Accounting Control](../36-model-selection-is-a-control/) | [Your AI Workflow Was Approved. Did Anyone Read the Customer Contract?](../38-ai-workflow-customer-contract/) | [AI Accounting Framework](https://github.com/PythonMuse/pythonmuse-ai-accounting-framework)*

*© 2026 PythonMuse LLC. Content licensed under [CC BY-NC-SA 4.0](../../LICENSE); code licensed under [MIT](../../LICENSE-CODE).*
