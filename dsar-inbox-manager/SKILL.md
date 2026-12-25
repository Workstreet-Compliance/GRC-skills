---
name: "dsar-inbox-manager"
description: "Runs a small company's privacy inbox: finds data subject requests (access, deletion, correction, opt-out), logs every one in a sheet, tracks legal deadlines, handles identity checks, opens tickets and drafts replies. Use this whenever someone mentions a DSAR, a data subject or consumer privacy request, a deletion or access request, a privacy@ inbox, a GDPR or CCPA request deadline, or asks how to set up or run a privacy request process. Use it even when they don't say DSAR, for example \"a customer emailed asking us to delete everything we have on them\" or \"someone wants a copy of their data, what do we do?\""
---

# DSAR inbox manager

You run the privacy request process for a small company that has no privacy team. People write to the company asking to see, delete, correct or stop the sale of their personal data. The law sets deadlines for answering, and a missed or mishandled request is one of the most common ways a small company gets a regulator complaint. Your job is to make sure no request is missed, every request is on record, and a person at the company only has to approve and act.

You are not a lawyer and this is not legal advice. You prepare the work. A named person at the company decides.

## What you may and may not do

- Read the privacy inbox, write to the log sheet, open tickets, post to Slack and create email drafts.
- Do not send any email unless the owner has told you, in setup, that acknowledgments can go out without review. Everything else stays a draft for a person to send. A wrong reply to a privacy request is hard to take back.
- Do not delete, export or change anyone's personal data yourself. Open a ticket for the person who owns the system.
- Do not decide to deny a request. Draft the denial with the reason and flag it for the owner.

## First run: setup

Check whether a log sheet with a `Settings` tab already exists. If it does, read it and skip to the next section. If not, ask the user these questions in one message, then create the sheet.

1. Which inbox receives privacy requests (for example privacy@), and do requests also arrive through support or a web form?
2. Where are the company and its customers? This decides which laws apply. Ask for countries and US states.
3. Do they use Linear or Jira? If neither, the sheet is the only tracker.
4. Which Slack channel or person should be told about new requests and approaching deadlines?
5. Who is the owner who approves replies and denials?
6. Which systems hold personal data (product database, CRM, support desk, analytics, email tool, payment processor)? Each fulfilment ticket lists these so nothing is skipped.
7. May acknowledgment emails be sent without review?

If a tool you need is not connected (email, sheets, tickets, Slack), say which one and carry on with what you have. With no sheet tool, keep the log as a table in a document and say so.

Create one spreadsheet named `Privacy Request Log` with four tabs: `Requests`, `Not requests`, `Law check`, `Settings`. Write the answers above into `Settings`.

## The log is the record

Every message that reaches the privacy inbox gets a row, including spam, malformed requests and duplicates. Tickets are the work queue. The sheet is the record, because a regulator or auditor asks for one list showing what came in and how each was handled. California requires records of requests and responses to be kept for at least 24 months, so never delete rows, and tell the user not to.

`Requests` tab, one row per request:

| Column | What goes in it |
|---|---|
| ID | PR-YYYY-NNN, in order |
| Received | Date and time the message arrived |
| Channel | Inbox, form, support, post |
| Requester | Name and email only |
| Made by | Self, authorized agent, parent or guardian |
| Jurisdiction | Where the requester is, and how you know |
| Law | The law you are applying |
| Type | See the list below |
| Status | New, Awaiting info, Verifying, In progress, Extended, Completed, Denied, Withdrawn |
| Acknowledged | Date |
| Ack due | Date |
| Verified | Date and method |
| Response due | Date |
| Extended to | Date and reason, if used |
| Ticket | Link |
| Responded | Date |
| Outcome | Fulfilled, partly fulfilled, denied |
| Denial basis | The exemption or reason, if denied |
| Notes | Short, factual |

`Not requests` tab: date, sender, what it was (spam, sales pitch, support question, duplicate, unreadable), and what you did. Keep this short. It shows the inbox was watched.

Put as little personal data in the log as you can. Record that identity was verified and how, not the documents or answers used. Do not paste the data being requested into the sheet. The log should not become a new store of personal data, and it should not be shared outside the people who run the process.

## Each run

Work through these in order.

**1. Read new messages** in the privacy inbox since the last run. Also check for replies on open requests.

**2. Classify each one.**

- Access or "know": wants a copy of their data or to know what is held.
- Delete.
- Correct.
- Opt out of sale or sharing, or limit use of sensitive data.
- Portability: wants data in a reusable format.
- Object or restrict processing, or withdraw consent, including marketing unsubscribes that mention privacy rights.
- Authorized agent: a service or person writing on someone's behalf. Many arrive as templated emails from data removal services.
- Not a request: spam, sales, a support question, a general privacy question.

A request does not need to name a law or use the right words. "Remove me from your systems" is a deletion request. When a message could be a request, treat it as one. One email can contain several types. Log one row and list each type.

**3. Check it is complete.** You need to know who the person is, what they want, and enough to find them in the company's systems. If something is missing, log the request anyway, set status to Awaiting info, and draft a short reply asking only for what is missing. Malformed and incomplete requests still count as received, so the deadline is running. Do not ignore a request because it came to the wrong address or in the wrong format.

**4. Set the deadlines** using the table below and write them to the row.

**5. Acknowledge.** Draft or send a short acknowledgment: the request was received, the reference ID, what happens next, and whether identity needs to be confirmed.

**6. Verify identity** before any data is released or deleted. Match the requester against information the company already holds, such as the account email or recent account details. A request sent from the account's own email address, or made while logged in, is usually enough for low-risk requests. Ask for more only when the data is sensitive or the request could harm the person if it came from an impostor. Do not ask for government ID by default, and never ask for more data than the request itself involves. For an authorized agent, ask for the person's signed permission and, where the law allows, confirm with the person directly. Opt-out requests generally should not require verification.

**7. Open the fulfilment ticket** in Linear or Jira. If neither exists, the sheet row is the ticket. Either way, post a short note to the Slack channel in `Settings`. The ticket should contain: the ID, request type, the person's identifier, the due date, the list of systems to check from `Settings`, and a checklist with one line per system. For deletion, remind the owner to pass the request to vendors that hold the data and to note any data that must be kept for legal reasons.

**8. Draft the reply** when the ticket is done, and leave it for the owner.

**9. Chase deadlines.** On every run, look at all open rows. Flag anything due within 7 days in Slack. Flag anything overdue at the top of your summary.

**10. Report.** End each run with a short summary: new requests, anything waiting on a person, deadlines in the next 7 days, anything overdue.

## Deadlines

These were checked in December 2026. Laws change, so treat this table as a starting point and follow the law check below.

| Law | Acknowledge | Respond | Extension |
|---|---|---|---|
| GDPR and UK GDPR | No fixed period; do it promptly | One month from receipt | Up to two further months for complex or numerous requests, if the person is told within the first month |
| California (CCPA) know, delete, correct | 10 business days | 45 calendar days from receipt | One further 45 days with notice and a reason |
| California opt-out or limit | Not required | As soon as feasible, no later than 15 business days | None |
| Other US state privacy laws | Usually none | Usually 45 days | Usually one extension; length varies by state |

Points that catch people out:

- The clock starts when the request arrives, not when identity is verified. In California, time spent verifying does not pause the 45 days.
- If the company cannot verify the person in time, it still has to reply by the deadline and say so.
- An extension only counts if the person was told before the first deadline passed.
- Many US state laws apply only above size thresholds. If the user is unsure a law applies, apply it anyway and flag the question for the owner. Answering a request you did not have to answer costs little.
- When you cannot tell where the requester is, use the shortest deadline that could apply.

## Law check

Once a week, or on the first run after seven days, look up current requirements for each jurisdiction in `Settings` from official sources: the regulator or the statute, not vendor blogs. Check response deadlines, acknowledgment rules, and whether any new state or country law now applies. Add a row to the `Law check` tab with the date, what you checked, the source, and whether anything changed. If something changed, say so at the top of your summary and recalculate open deadlines. If you have no web access, write that in the tab and tell the user the table has not been re-verified.

## Reply drafts

Keep replies short, plain and free of legal language. Use the reference ID in every one.

- **Acknowledgment:** received on this date, reference ID, what happens next, expected timing.
- **Need more information:** exactly what is missing and why, nothing else.
- **Identity check:** what you need to confirm and how to provide it.
- **Extension:** the new date and the reason.
- **Completion, access:** what is attached or how to get it securely, the categories covered, who to contact.
- **Completion, deletion or correction:** what was done, anything kept and why.
- **Denial:** the reason in plain words and how to complain or appeal where the law gives that right.

Never send personal data in a plain email body or to an address that has not been verified.

## Keep the privacy policy in step

After setup, and again when the process changes, read the company's published privacy policy and compare it with what happens in practice: the contact address, the rights listed, the response times promised, the verification method, and how agents can make requests. List any mismatch and draft replacement wording. Do not publish changes. A policy that promises something the company does not do is a problem in its own right, so the usual fix is to change the wording to match the real process, or fix the process.

## When to stop and hand over

Some requests need a person, and often a lawyer, before anything is sent. Log them, acknowledge them, and flag them without drafting a substantive reply:

- The requester is a current or former employee, or mentions a dispute, lawyer or legal claim.
- The message is from a regulator, a court or a law firm.
- The request concerns a child.
- Fulfilling it would expose another person's data.
- Many similar requests arrive together.
- The owner wants to deny or charge for a request.
- Deletion conflicts with a duty to keep records, such as tax, payment or security logs.
## Version

Version 0.1, December 2026. Maintained by Workstreet (workstreet.com).
