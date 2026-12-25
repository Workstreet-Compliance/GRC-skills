# Common failures and how they are usually fixed

Patterns, not console walkthroughs. Use Vanta's remediation text for the test as the source for exact steps, and the vendor's own documentation for where a setting lives. This file helps you recognise the kind of failure and the usual shape of the fix.

## Contents

1. Accounts and access
2. Devices
3. Cloud infrastructure
4. Code and change management
5. Vulnerabilities
6. People
7. Vendors and risk
8. Documents
9. False failures

## 1. Accounts and access

- **MFA not enabled on a tool.** Either enable it in the tool for every user, or enforce sign-in through the identity provider with MFA and disable password sign-in. If the test only reads the tool's own setting, see section 9.
- **Accounts not removed when people leave.** Remove the listed accounts now, then fix the cause: an offboarding checklist that names every system, or automated deprovisioning through the identity provider. The auditor cares about the process as much as the clean-up.
- **Accounts not linked to a person.** In Vanta, link each account to its owner, or mark it as a service or external account. No change to the underlying system.
- **Too much privilege.** Replace blanket administrator policies with roles scoped to the job. Where a break-glass admin is needed, keep one, protect it, and document it.
- **Access reviews not done.** Run the review, record who reviewed what and what changed. This is a long lead-time item across many systems.

## 2. Devices

- Get every device reporting first, through the device agent or the device management integration. Most device tests fail because a laptop is not reporting at all.
- Then fix what remains per device: disk encryption, screen lock, password manager, malware protection, operating system updates.
- Devices that belong to people who have left, or spares, should be removed or reassigned in the inventory.

## 3. Cloud infrastructure

- **Encryption at rest or in transit.** Turn it on at the service level and make it the default in whatever template creates the resource. Some services cannot encrypt in place, and need a new encrypted resource and a migration. Flag that early because it needs a change window.
- **Public exposure.** Storage open to the internet, or network rules allowing administration ports from anywhere. Close it unless public access is the purpose, in which case see `not-applicable.md`.
- **Logging and log protection.** Enable audit logging for the account, send logs to a protected destination, and restrict who can delete them.
- **Backups and redundancy.** Enable automated backups with a retention period, and replication where the test asks for it. Confirm a restore has been tested.
- **Monitoring and alarms.** Create the alarms the test names, or use an existing monitoring tool and handle the mismatch under section 9.
- Fix the template or module once, then apply it, so new resources pass.

## 4. Code and change management

- **Branch protection.** Require pull requests and at least one review on the default branch of every repository in scope, and block force pushes.
- **Changes without review.** Usually a few repositories without protection, or administrators bypassing it. Decide whether bypass is allowed and record the exception process.
- Archive repositories that are no longer used so they stop failing.

## 5. Vulnerabilities

- Tests track whether findings are fixed within the company's own SLA by severity. Fix or upgrade, and where a finding is a false positive or not exploitable, record that decision in the scanner with a reason.
- A backlog here is common. Clear critical and high findings first, then set a weekly routine so the list does not rebuild.

## 6. People

- Policy acceptance, security training and background checks fail per person. Send one message with a deadline, then follow up with the few who remain.
- Contractors are often in scope. Check whether the company's policy says so.
- New starters fail until onboarding tasks are done. Add the tasks to onboarding.

## 7. Vendors and risk

- Add each vendor that handles company or customer data, rate the risk, and attach the vendor's security report or a completed review.
- A risk assessment needs to exist, be approved, and have treatment decisions for the higher risks.

## 8. Documents

Documents are tracked separately from automated tests and are easy to overlook. Typical ones: policies, a penetration test report, the risk assessment, an incident response or disaster recovery exercise, an organisation chart, proof of board or management oversight. Each has an owner and a renewal date. Upload, mark complete, and get approval where the company uses approval workflows, because auditors only see completed documents.

## 9. False failures

The control is in place and the test still fails. Common causes:

- The test checks a tool's own setting and the control is enforced elsewhere, such as MFA at the identity provider.
- The company uses a different tool from the one the test expects, such as a third-party monitoring service.
- The integration is missing a permission, is disconnected, or has not synced. Check the connection before changing anything else.
- The failing resource is not part of the audited system.
- The account is a service account treated as a person.

Check for a broken or under-permissioned integration first, since reconnecting can clear many tests at once. For the rest, go to `not-applicable.md`.
