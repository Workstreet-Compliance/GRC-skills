# Vanta MCP starter

A skill for Vanta customers who want to connect an AI assistant to Vanta through the Vanta MCP server and use it safely. Written and maintained by Workstreet. Not affiliated with or endorsed by Vanta.

Ask it things like:

- How do I connect Claude to Vanta?
- Is it safe to let an AI tool into our Vanta account?
- I connected Vanta. Now what?
- Can the assistant see our failing tests and tell me what to fix first?

## What it does

- Helps you decide which Vanta account should connect and which tools to switch off, before you connect.
- Gives the connection steps for your AI tool and Vanta region.
- Runs a read-only first session: confirms the account, then tours frameworks, tests, audits, vulnerabilities and vendors.
- Offers ten jobs worth running, each with a prompt and the output to expect.
- Sets rules for any change in Vanta: read first, show the change, wait for a yes, keep a list.

## What it does not do

- It does not assume a tool exists. It lists what your connection has.
- It does not change anything in Vanta without showing the exact change and getting approval.
- It will not help hide a gap by deactivating a test or scoping out a resource that applies.

## Files

- `SKILL.md`: the instructions.
- `references/setup.md`: connection details from Vanta's documentation, with the date checked.
- `references/jobs.md`: the ten jobs, with prompts.

## Using it

The skill follows the open Agent Skills format: a folder with a `SKILL.md` file. Add the folder to any tool that reads that format. In Claude Code, place it under `.claude/skills/`.

More about this skill: https://www.workstreet.com/ai-skills/vanta-mcp-starter

## Limits

The Vanta MCP server is in beta and changes. Vanta's own documentation is the authority on setup and capabilities. Practical guidance, not audit or legal advice.

Version 0.1, December 2026. Vanta is a trademark of Vanta Inc.
