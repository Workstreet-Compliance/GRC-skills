# Jobs to run once connected

Each job says what to read, what to hand back, and what not to do. Start every job by listing the tools available: names differ between releases. All of these are read-only unless the person asks for a change.

## What to fix first

- **Read:** tests that need attention, each test's failing items, remediate-by date, severity and mapped frameworks; audits and their dates.
- **Hand back:** five groups. Fix first, start now because it takes calendar time, group under one root cause, scope out with a reason, and can wait. Lead with three things to do this week.
- **Prompt:** "List our failing Vanta tests and tell me what to fix first for our audit on [date]."
- **Goes deeper:** vanta-test-fixer.

## Audit readiness

- **Read:** the upcoming audit, its framework and window; controls with failing or missing evidence; documents that are overdue; policies not approved or not accepted by staff.
- **Hand back:** what the auditor is likely to request, where evidence is thin, and an owner for each gap. Two weeks out, this is the working list.
- **Prompt:** "Our [framework] audit window opens on [date]. Where is our evidence thin?"

## Framework gap

- **Read:** frameworks in use; the gap analysis for the framework being considered; which existing controls already map to it.
- **Hand back:** what carries over, what is new, and the order of work.
- **Prompt:** "We have SOC 2. What would ISO 27001 add?"
- **Goes deeper:** framework-adder.

## Policy check

- **Read:** the policies and their contents; any contradictions Vanta reports; acceptance status.
- **Hand back:** each promise with a number, a named role, a tool or a frequency, marked kept, not kept or unknown, with replacement text where the policy should change.
- **Prompt:** "Read our policies and list the promises we are not keeping."
- **Goes deeper:** policy-reality-check.

## Vendor triage

- **Read:** the vendor list with risk level, data shared, review status and last review date; discovered vendors not yet added.
- **Hand back:** vendors ranked for review: those holding customer or employee data with no completed review first. For each, what is missing.
- **Do not:** set or change a vendor's risk decision without the person approving that specific change.
- **Prompt:** "Which of our vendors most need a security review, and why?"

## Vulnerability deadlines

- **Read:** open vulnerabilities with severity, asset, owner and deadline; the company's remediation time limits.
- **Hand back:** what is past due and what falls due this fortnight, grouped by owner and by fix. One patch often clears many entries.
- **Prompt:** "What vulnerabilities are past their deadline, grouped by who owns them?"

## Access review status

- **Read:** access reviews, their status and due dates; systems with accounts but no review; accounts belonging to people who have left.
- **Hand back:** overdue reviews, systems not covered, and accounts to remove now.
- **Prompt:** "Are our access reviews up to date, and which systems are not covered?"

## Risk register

- **Read:** the risk register and scenarios; failing tests, open vulnerabilities and vendor issues that are not reflected in it.
- **Hand back:** proposed entries written as business events, each tied to the findings behind it, and existing entries with no owner or treatment.
- **Do not:** create or change register entries without approval of each one.
- **Prompt:** "What open findings are missing from our risk register?"
- **Goes deeper:** risk-register-builder.

## Leadership update

- **Read:** framework status, audits, the count and trend of failing tests, top risks, open vulnerabilities past deadline.
- **Hand back:** one page: where the program stands, what changed, the decisions needed.
- **Prompt:** "Write a one-page security and compliance status for leadership from our Vanta data."
- **Goes deeper:** cyber-risk-reporting.

## Weekly digest

- **Read:** the same five checks as the first-session tour.
- **Hand back:** what changed since last week, what is newly overdue, and the three things to do. Keep it to a screen.
- **Prompt:** "Give me this week's compliance digest: what changed, what is overdue, what to do."
- **Note:** if the AI tool can run on a schedule, connect it with a least-privileged account for this job.
