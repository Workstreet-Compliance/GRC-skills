# Framework adder

A skill for companies that have SOC 2 and are being asked for ISO 27001, HIPAA or FedRAMP. It works out whether you need the framework, what carries over, what is new and the order of the work. Written and maintained by Workstreet.

Ask it things like:

- A European customer says SOC 2 isn't enough. What do we do?
- We have SOC 2. How far are we from ISO 27001?
- A hospital wants us to sign a BAA. What does that commit us to?
- We're adding ISO 27001 in Vanta. What's actually new?

## What it does

- Reads the buyer's request and says whether the framework is needed, or whether something smaller satisfies them for now.
- Maps your existing program into three columns: reusable as it stands, reusable with a change, and new.
- Lists the requirements that have no SOC 2 counterpart, clause by clause.
- Puts the new work in order and separates documents from work that has to run before it counts.
- Drafts what you can truthfully tell buyers at each stage.

## What it does not do

- It does not quote a percentage of overlap. That number hides the work that matters.
- It does not invent prices or durations.
- It will not write "ISO 27001 certified" before a certificate exists, or "HIPAA certified" at all.
- It does not plan FedRAMP as an add-on. It routes that to the fedramp-20x-readiness skill.

## Files

- `SKILL.md`: the instructions.
- `references/iso-27001.md`: what carries over, what is new by clause, the 2022 additions and the certification process.
- `references/hipaa.md`: who must comply, what is new with citations, and the current rule status.

## Using it

The skill follows the open Agent Skills format: a folder with a `SKILL.md` file. Add the folder to any tool that reads that format. In Claude Code, place it under `.claude/skills/`.

More about this skill: https://www.workstreet.com/ai-skills/framework-adder

## Limits

Covers ISO 27001 and HIPAA for a company with SOC 2. Law and standards change, so the skill checks the source and says the date. Your certification body, auditor and counsel decide. Practical guidance, not audit or legal advice.

Version 0.1, December 2026.
