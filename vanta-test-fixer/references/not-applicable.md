# Deactivating a test or scoping out a resource

Sometimes the right fix is not a fix. A test may not apply to the company, or the control may be met in a way Vanta cannot see. This file covers when that is legitimate, when to do it, and how to write a reason an auditor can accept.

## What the options are

- **Deactivate a test.** Turns off monitoring for the whole test. Use when the test does not apply to the business at all, or the company meets the control with a different tool and will give manual evidence instead.
- **Deactivate monitoring for a resource on a test.** Leaves the test running for everything else. Use when one resource is a genuine exception.
- **Mark a resource out of scope.** Removes the resource from the framework. Use for resources that are outside the audited system, such as a sandbox account or a personal test project.

Menu names and options change. Point the person to Vanta's help center for the current steps instead of describing clicks from memory.

## The reason is read by the auditor

Vanta shows auditors the resource name and the reason for a deactivated or out-of-scope resource. Write every reason as if the auditor will read it, because they will.

## Timing

Make these decisions before the observation window starts. Vanta's guidance for the window says not to disable tests or scope users and systems out while it is running, and to contact the auditor if that becomes necessary. Inside the window, draft the reason, send it to the auditor, and act once they agree.

## When it is legitimate

- **The thing does not exist.** No on-call rotation tool, no customer-facing mobile app, no physical office. A test about something the company does not have does not apply.
- **The control is met another way.** The test checks one tool's setting and the company enforces the control elsewhere. A common case: a test checks an application's own two-factor setting, and the company enforces multi-factor at the identity provider for every sign-in to that application. The control is met. Vanta cannot see it from that test.
- **The resource is not part of the audited system.** Development sandboxes, demo accounts, resources that never hold production or customer data.
- **The account is not a person.** Service accounts and shared mailboxes flagged by tests meant for human users. Mark them as non-human in Vanta where that option exists, which is better than deactivating.
- **A compensating control covers the risk.** The specific setting is not possible, and another control addresses the same risk. This needs the auditor's agreement.

## When it is not

- The control applies and nothing meets it. Fix it, or let it show and explain it.
- The resource is in production or holds customer data and someone wants it "out of scope" to clear the list.
- The reason would not be true if the auditor asked a follow-up question.
- The person wants the deadline to go away. Deactivating to dodge a remediation date is visible and reads badly.

If asked to write a reason for one of these, say no to that and offer the fix or an honest explanation of the exception instead. This is the one place the skill should refuse, because a false reason puts their report at risk.

## How to write the reason

A good reason answers four things in two or three sentences:

1. What the test checks and why it does not fit here.
2. What meets the control instead, and where the evidence is.
3. Who decided, and when.
4. When it will be looked at again.

Keep it factual. No adjectives, no "low risk" without saying why.

**Example: control met at the identity provider**

> This test checks the application's native two-factor setting. All access to the application is through single sign-on with our identity provider, which enforces multi-factor authentication for every user, and password sign-in to the application is disabled. Evidence: identity provider MFA policy and the application's SSO enforcement setting. Approved by [name, role] on [date]. Reviewed at each access review.

**Example: resource outside the audited system**

> This storage bucket holds public marketing assets only. It contains no customer or production data and is not part of the system described for the audit. Approved by [name, role] on [date]. Reviewed quarterly.

**Example: not a human account**

> This is a service account used by the deployment pipeline. It cannot sign in interactively and its key is stored in the secrets manager and rotated on the schedule in our access policy. Approved by [name, role] on [date].

Fill in only what the person has confirmed. Leave a bracketed blank for anything you do not know, and tell them the statement has to be true as written. Then remind them to confirm the approach with their auditor, who has the final say.
