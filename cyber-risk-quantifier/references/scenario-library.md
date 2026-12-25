# Scenario library

Starting points for common cyber scenarios. Each is a pattern to adapt: replace the bracketed parts with the company's own asset and threat, and drop it if it does not apply. None comes with figures. Frequency and loss are always estimated for the company in front of you.

For AI scenarios, read `ai-scenarios.md`.

## How to use it

Pick the few scenarios the decision turns on. Rewrite each as one sentence naming the asset, threat, route and effect. Then note which kinds of loss apply, because that decides what you ask them for.

## Data confidentiality

| Scenario | Loss kinds to ask about | What usually drives the size |
|---|---|---|
| An external criminal uses a stolen credential to copy [customer records] from [system] | Response, fines and judgments, reputation | Number and type of records, contract and legal notification duties, share of revenue from affected customers |
| A misconfigured [storage or database] exposes [records] to the internet | Response, fines and judgments, reputation | How long it was exposed, whether access can be ruled out from logs |
| A former employee's or contractor's account is used to reach [data] | Response, fines and judgments | What the account could reach, whether use would be noticed |
| An employee sends [sensitive data] to the wrong recipient or an unapproved tool | Response, sometimes fines | Type of data, whether it can be recalled |
| A lost or stolen laptop holds [data] | Response, replacement | Whether the disk is encrypted and that can be shown |
| A vendor holding [company data] is breached | Response, fines and judgments, reputation | What the vendor holds, contract terms on liability and notification |

## Availability

| Scenario | Loss kinds to ask about | What usually drives the size |
|---|---|---|
| Ransomware encrypts [production systems or corporate systems] | Productivity, response, replacement, reputation | Days to restore, revenue per day, whether backups are tested and out of reach |
| A critical vendor or cloud service is down for [period] | Productivity, fines (service credits) | Dependence on the vendor, SLA penalties owed to customers |
| A failed change or deployment takes [service] down | Productivity, fines (service credits) | Time to detect and roll back |
| A denial of service attack makes [service] unreachable | Productivity, response | Duration, protection already in place |

## Integrity and fraud

| Scenario | Loss kinds to ask about | What usually drives the size |
|---|---|---|
| A fraudulent payment instruction is acted on (business email compromise) | Direct money lost, response | Payment approval steps, typical payment size, recovery chances |
| An attacker alters [financial or customer data] in [system] | Response, productivity, fines | Time to detect, ability to restore a known good state |
| Malicious code reaches production through a compromised dependency or pipeline | Response, productivity, reputation | What the code could reach, how many customers run it |
| An insider with access changes or deletes [data] on purpose | Response, replacement | Separation of duties, logging |

## Compliance and commercial

These are business events caused by a security condition. They are often the largest risks for a growing company and are easy to miss because nothing is attacked.

| Scenario | Loss kinds to ask about | What usually drives the size |
|---|---|---|
| A required attestation or certification lapses or is qualified, and [customers or deals] depend on it | Reputation (lost and delayed revenue), response | Contract value tied to the report, renewal dates |
| A customer audit or questionnaire finds a gap and a deal is lost or delayed | Reputation (lost revenue) | Deal size, how many deals share the gap |
| A regulator finds the company out of line with [obligation] | Fines and judgments, response | Enforcement record for comparable firms, counsel's view |
| An incident breaches a contract commitment to [customer] | Fines and judgments (contract penalties), reputation | Penalty and termination clauses |

## Splitting a topic into scenarios

When someone brings a topic, split it by asking which asset and which effect.

- **"Ransomware"**: production down, corporate systems down, data stolen and published. Three scenarios with different loss kinds.
- **"Third-party risk"**: the vendor is breached and your data is exposed, the vendor is down and you cannot operate, the vendor is the route into your systems.
- **"Insider threat"**: mistake, misuse by a current employee, access left open for a former one.
- **"A pen test finding"**: what the finding lets an attacker reach, and what they would do there.

Two or three well-defined scenarios beat ten vague ones.
