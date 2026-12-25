# DSAR inbox manager

A skill that runs the privacy request process for a small company with no privacy team. It finds data subject requests in your privacy inbox, logs every one, tracks the legal deadlines, and prepares the replies for a person to approve. Written and maintained by Workstreet.

Ask it things like:

- A customer emailed asking us to delete everything we have on them. What do we do?
- Someone wants a copy of their data.
- Set up a privacy request process for our privacy@ inbox.
- Check the privacy inbox for new requests.

## What it does

- Reads the privacy inbox and classifies each message: access, delete, correct, opt out, portability, objection, authorized agent or not a request.
- Logs every message in a Privacy Request Log sheet, including spam and duplicates.
- Sets acknowledgment and response deadlines and flags anything due within 7 days.
- Handles identity checks and opens a fulfilment ticket that lists each system to check.
- Drafts every reply for the owner to send.
- Checks current legal requirements from official sources once a week.

## What it does not do

- It does not send email unless the owner has said acknowledgments can go out without review.
- It does not delete, export or change anyone's personal data.
- It does not decide to deny a request.
- It stops and hands over when a request involves an employee, a dispute, a regulator, a law firm or a child.

## Using it

The skill follows the open Agent Skills format: a folder with a `SKILL.md` file. Add the folder to any tool that reads that format. In Claude Code, place it under `.claude/skills/` in your project. It works best with your privacy inbox, a spreadsheet tool, a ticket tool and Slack connected. If one is not connected, it says which and carries on with what it has.

More about this skill: https://www.workstreet.com/ai-skills/dsar-inbox-manager

## Limits

The deadlines in the skill were checked in December 2026 and laws change. It is not a lawyer and this is not legal advice. A named person at your company decides.

Version 0.1, December 2026.
