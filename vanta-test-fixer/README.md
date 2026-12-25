# Vanta test fixer

A skill for companies on Vanta that have failing tests and an audit coming. It helps you work out what to fix first, what shares a root cause, what can honestly be scoped out, and what your auditor will see. Written and maintained by Workstreet.

Ask it things like:

- Why is this Vanta test failing, and how do I fix it on our stack?
- We have 40 items that need attention and our SOC 2 window starts in three weeks. What do we do first?
- MFA is enforced through our identity provider but the test still fails. What do we tell the auditor?
- Turn this list into tickets for my engineers.
- Write a one-page plan I can share with the team.

## What it does

- Sorts failing tests into an order based on your audit type and dates.
- Groups tests under root causes so one fix clears many.
- Flags items with long lead times so they start early.
- Drafts truthful reasons for deactivating a test or scoping out a resource, and says when that is not appropriate.
- Produces a shareable fix-by plan, engineer-ready tickets, and a summary you can send if you want outside help.

It covers SOC 2, ISO 27001, HIPAA and GDPR. It works from what you paste in, or from Vanta's connector if you have it linked, in which case it reads only.

## What it does not do

- It does not replace Vanta's remediation guidance. It uses that guidance and adds prioritising and audit judgment.
- It does not decide scope. Your auditor does.
- It will not write a reason that hides a real gap.

## Using it

The skill follows the open Agent Skills format: a folder with a `SKILL.md` file, a `references` folder and an `assets` folder. Add the folder to any tool that reads that format. In Claude Code, place it under `.claude/skills/` in your project.

## Limits

Practical guidance, not audit or legal advice. Not affiliated with or endorsed by Vanta.

Version 0.2, December 2026.

More about this skill: https://www.workstreet.com/ai-skills/vanta-test-fixer
