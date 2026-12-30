# Risk register builder

A skill for companies that need a security and AI risk register they will keep using, or need to repair one that has gone stale. It writes the entries from your own findings and systems, on your own scale. Written and maintained by Workstreet.

Ask it things like:

- Our auditor wants to see our risk assessment and we don't have one.
- We have 60 risks in a spreadsheet and no owners. Clean it up.
- Turn these failing tests and the pen test into register entries.
- What are our top security and AI risks?

## What it does

- Turns findings, failing tests, audit exceptions and vendor issues into risks written as business events.
- Merges duplicates and groups findings into the few events they add up to.
- Rates each risk on your scale, with a reason, or proposes a simple scale if you have none.
- Fills a register sheet with an owner, a treatment and a due date for each risk.
- Lists what is missing: owners, decisions, areas with no entry.
- Writes the methodology paragraph auditors ask for, and a review rhythm.

## What it does not do

- It will not adjust a rating to get under appetite or to win budget.
- It does not invent owners, dates, figures or controls. Unknowns go in square brackets.
- It does not accept a risk. A named person at your company does.
- It does not run a quantitative model. The cyber-risk-quantifier skill does that.

## Files

- `SKILL.md`: the instructions.
- `assets/risk-register-template.csv`: the register columns with two worked rows.

## Using it

The skill follows the open Agent Skills format: a folder with a `SKILL.md` file. Add the folder to any tool that reads that format. In Claude Code, place it under `.claude/skills/`.

More about this skill: https://www.workstreet.com/ai-skills/risk-register-builder

## Limits

Covers security, privacy and AI risks on a qualitative scale. Your auditor decides whether the register meets the framework. Practical guidance, not audit or legal advice.

Version 0.1, December 2026.
