# Pen test report explainer

A skill for teams that have received a penetration test report and need to act on it. It turns the report into a fix order, tickets, a retest plan and wording for executives, customers and auditors. Written and maintained by Workstreet.

Ask it things like:

- The testers sent a 60-page PDF with 4 highs. What do we fix first?
- Do we have to fix all of these before our SOC 2 audit?
- A customer wants proof we've been tested. What can we send?
- Turn this report into tickets for engineering.

## What it does

- Reads the scope, method and limits of the test before judging the findings.
- Sets a fix order from real exposure: what faces the internet, what data it reaches, what chains together.
- Groups findings by root cause and writes one engineer-ready ticket for each.
- Plans the retest and lists what an auditor will ask for.
- Drafts a customer-facing summary that says what was tested, found and fixed.

## What it does not do

- It never lowers or hides a finding. Its own priority sits beside the tester's rating, labeled.
- It does not write "passed" or "no vulnerabilities". A pen test is not pass or fail.
- It does not write anything that reads as if the testing firm issued it.
- It cannot verify a fix. Only a retest does that.

## Files

- `SKILL.md`: the instructions.
- `references/scoring.md`: how to read CVSS scores and the four exposure questions.
- `references/frameworks.md`: what SOC 2, ISO 27001, PCI DSS, HIPAA and FedRAMP expect.

## Using it

The skill follows the open Agent Skills format: a folder with a `SKILL.md` file. Add the folder to any tool that reads that format. In Claude Code, place it under `.claude/skills/`.

More about this skill: https://www.workstreet.com/ai-skills/pen-test-report-explainer

## Limits

A pen test report describes how to break into your systems. Check that your AI tool is approved for that data before uploading it. Your auditor decides what counts as evidence. Practical guidance, not audit or legal advice.

Version 0.1, December 2026.
