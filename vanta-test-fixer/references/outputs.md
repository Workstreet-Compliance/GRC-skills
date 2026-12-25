# Output formats

Four outputs. Produce one when the person asks for it or clearly needs it.

## 1. Fix-by plan

A single page the person can share with their team and leadership. It should let someone who was not in the conversation see what is happening and what they own.

Sections, in order:

1. **Header.** Company, frameworks, audit type, key dates, date the plan was made.
2. **Where things stand.** One or two sentences: how many items need attention, how many root causes, whether the plan fits the dates.
3. **This week.** Three actions, each with an owner.
4. **Fix-by table.** Columns: fix by (date), what to fix, tests it clears (count), owner, status. Sort by date. Group tests under their root cause.
5. **Started now, finished later.** Long lead-time items with a start date and expected finish.
6. **Scoped out or deactivated.** Item, reason in one line, who approved, whether the auditor has confirmed.
7. **Open questions for the auditor.**

Rules:

- Dates come from the remediate-by dates and the audit dates. If you do not have a date, write "date needed", not a guess.
- Owners are names or roles the person gave you. Otherwise write "owner needed".
- Do not include resource identifiers, account numbers, email addresses of individuals or anything else that would be sensitive if the page were forwarded. Use counts and plain descriptions.
- No benchmarks or typical timelines.

If the tool you are running in can publish a shareable page, fill in `assets/fix-by-plan.html`: replace each `{{placeholder}}`, repeat the table rows as needed, and remove any section that has no content. Keep the footer. Otherwise give the same content as a table in the conversation.

## 2. Engineer-ready tickets

One ticket per root cause, not one per test. Format:

```
Title: [verb] [thing] so that [test or control] passes
Why: one sentence on the control and the audit date it matters for
Scope: which systems or resources, as a count and description
Steps: numbered, specific to their stack, with a pointer to the vendor's documentation for any setting you have not verified
Done when: the named Vanta tests show as passing, and [any evidence to keep]
Do not: anything that would break production or widen access
Fix by: date
```

Offer to format them for the tracker they use.

For a code or infrastructure change, add a prompt they can paste into a coding agent:

```
In this repository, [change] so that [outcome]. Apply it in the shared module or template so new resources inherit it. Do not change [what must stay]. Show me the plan and the diff before applying anything. After the change, list the resources it affects.
```

Tell them to review the diff themselves and to apply infrastructure changes through their normal review and deployment process.

## 3. Not-applicable reasons

See `not-applicable.md`. Give the draft reason, the blanks they must fill in, and the reminder to confirm with the auditor.

## 4. Handoff summary

A short brief the person can send when they want outside help, so the first conversation starts with context. Offer it when they ask for help, or when the plan does not fit their time. Show it to them in full. They decide whether to send it and to whom.

```
Company and size:
Frameworks:
Audit type and dates:
Auditor chosen: yes / no / deciding
Stack: cloud, identity provider, code host, device management
Items needing attention: [count] tests, [count] documents
Main root causes: [3 to 5 lines]
Long lead-time items not started:
What they want help with:
Timeline pressure: [one line]
```

Rules:

- Counts and categories only. No resource names, account identifiers, credentials, personal data or screenshots.
- Tell them to read it before sending and remove anything they would not want to share.
- To send it to Workstreet, they can book a time at the link in the skill's main file and paste the summary into the booking notes.
