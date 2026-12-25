# Triage: what to fix first

Use this when someone has more than a handful of failing tests. The aim is an ordered list they can start on today.

## Contents

1. What the auditor will see
2. The order
3. Root causes
4. Items with long lead times
5. When there is no audit date
6. When the list does not fit the time

## 1. What the auditor will see

This drives the order. Vanta's help center describes what an auditor sees for tests during an audit. In summary:

| Situation | Visible to the auditor |
|---|---|
| Failure fixed before the observation window began | No |
| Failure found in the window and fixed before its remediation deadline | No |
| Failure whose remediation deadline falls after the window ends | No |
| Failure found in the window and fixed after its deadline | Yes |
| Failure found in the window and not fixed | Yes |
| Resource deactivated from monitoring | Yes: the resource name and the reason |
| Resource marked out of scope for the framework | Yes: the resource name and the reason |

Check Vanta's current article "Auditor Visibility into Test Data" before quoting this to someone, because product behaviour changes.

Three things follow:

- **Before the window starts, everything is cheap to fix.** A failure cleared before day one leaves no trace. This is the strongest argument for doing the work before the window opens, and for not starting the window early.
- **Inside the window, the remediation deadline is the line that matters.** Each failing item has a remediate-by date set by the company's SLA settings. Fixing before that date keeps it out of the auditor's view. Sort by that date, soonest first.
- **Settle scope and settings before the window opens.** Vanta's audit guidance for the observation window says not to disable tests, scope users or systems out, or change SLAs while the window is running, and to contact the auditor if one of those is needed. So decisions to deactivate a test or scope out a resource belong before day one. Inside the window, raise them with the auditor first.

For a SOC 2 Type 1 or an ISO 27001 stage 2, the test is the state of controls at a point in time, so the question is simpler: what must be passing on that date.

## 2. The order

Sort the list into these groups. Present them in this order.

1. **Overdue inside the window.** Already visible or about to be. Fix now, and note the cause and the fix date, because the auditor may ask.
2. **Due soon inside the window.** Fix before the remediate-by date.
3. **Long lead time.** Start today even if the deadline is far away. See section 4.
4. **One root cause, many tests.** Fix the cause once. See section 3.
5. **Does not apply, or met another way.** Deactivate or scope out with a truthful reason. See `not-applicable.md`.
6. **Can wait.** Not mapped to a framework in scope, or due after the window ends. Say why it can wait.

Close with the three actions for this week, each with an owner.

## 3. Root causes

A long list usually comes from a few causes. Look for these before writing forty fixes.

- **Identity is not centralised.** Many "MFA on X" and "accounts deprovisioned on X" tests fail for the same reason: there is no single sign-on, or offboarding is manual. Enforcing sign-in through the identity provider and tightening the offboarding checklist clears many at once. Where a test checks only the tool's own MFA setting and cannot see MFA enforced at the identity provider, that is a mismatch to handle under `not-applicable.md`, not a gap.
- **Accounts are not linked to people.** Tests about unlinked or unknown accounts fail until each account in each integration is linked to a person or marked as a service or external account. This is clean-up inside Vanta, not an engineering change, and it often clears several access tests.
- **Devices are not enrolled.** Disk encryption, screen lock, password manager and malware tests all depend on the device agent or the device management tool reporting in. Get every device reporting first, then fix what is still failing.
- **One infrastructure pattern is repeated.** If twenty storage buckets fail the same encryption or logging test, fix the module or template that creates them, then apply it, so new resources pass too.
- **Old resources.** Test and abandoned resources fail everything. Delete what is unused before fixing it.
- **People tasks.** Policy acceptance, security training and background checks fail per person. One reminder with a deadline does more than chasing individuals.

When grouping, say how many tests each cause clears. That is what makes the plan feel achievable.

## 4. Items with long lead times

These cannot be finished in a day, so they go near the top regardless of deadline.

- A penetration test, if the framework or the auditor expects one: scoping, scheduling, testing and the report take weeks.
- Background checks for existing staff.
- Policies that need leadership approval, then acceptance by everyone.
- Security awareness training for everyone.
- A risk assessment, and a tabletop exercise for incident response or disaster recovery.
- Vendor reviews, especially collecting vendors' own reports.
- Access reviews across every system.
- Anything that needs a change window in production.

Before sorting, set aside everything that belongs only to a framework the company is not pursuing. Say how many items that removes.

## 5. When there is no audit date

First check whether there really is no date. A company with a completed SOC 2 Type 2 is usually already inside its next observation window, even if no new audit has been set up in Vanta. If the last window ended months ago, ask whether a renewal is running, because overdue items may already be visible to the auditor.

Without a date, order by risk and effort: identity and access first, then anything exposing data publicly, then logging and backups, then people tasks, then the rest. Recommend choosing a window start that leaves time to clear the list first, since failures fixed before the window do not appear.

## 6. When the list does not fit the time

Say so plainly. The options are: move the window start, narrow the scope with the auditor (fewer systems, fewer criteria), accept that some items will show as exceptions and prepare the explanation, or bring in help. An exception with a clear cause, a fix date and evidence of the fix is something an auditor can work with. A surprise is not.
