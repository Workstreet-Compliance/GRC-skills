# Policy reality check

A skill for companies that adopted template or generated security and privacy policies. It reads your policies as a list of promises, checks each promise against how the company operates, and closes every gap by changing the practice or changing the policy. Written and maintained by Workstreet.

Ask it things like:

- We just approved all the policies in our compliance tool. Are we good?
- Our access policy says quarterly reviews and we've never done one. What do we do?
- Review our policies before our SOC 2 audit.
- What do our policies commit us to?

## What it does

- Pulls out every statement in your policies that commits you to something checkable.
- Marks each promise as kept, evidence missing, not kept, does not fit or unknown.
- Finds contradictions, missing references, undefined roles, untestable wording and template leftovers.
- Writes replacement text you can paste, labeled Replace, Add or Cut.
- Produces a promise register, a fix pack, an obligations summary and a calendar of recurring obligations.

## What it does not do

- It will not weaken a policy to hide a gap.
- It does not invent your company's facts. Missing names, tools and time limits go in square brackets for you to fill in.
- It does not treat missing evidence as proof that a control failed.
- It does not edit, approve or publish anything in your systems unless you ask for that specific change.
- It does not decide whether a revised policy meets the framework. Your auditor does.

## Using it

The skill follows the open Agent Skills format: a folder with a `SKILL.md` file. Add the folder to any tool that reads that format. In Claude Code, place it under `.claude/skills/` in your project.

More about this skill: https://www.workstreet.com/ai-skills/policy-reality-check

## Limits

Covers security and privacy policies written for SOC 2 and ISO 27001 programs. The method works for other frameworks, but this version does not check the text against their requirements in detail. Practical guidance, not audit or legal advice.

Version 0.2, December 2026.
