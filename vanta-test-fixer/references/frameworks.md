# What a failing test means under each framework

The same Vanta test can map to several frameworks. What a failure costs depends on which one the company is being assessed against. Read the section for their framework. If they have more than one, the strictest reading sets the order.

## SOC 2

- **Type 1** is the design of controls at a point in time. What matters is that the tests are passing on the as-of date and the documents exist.
- **Type 2** is operation over an observation window, often three months for a first report and twelve after that. A failure inside the window that is not fixed within the remediation deadline can become an exception in the report. One exception does not fail the audit. A pattern of them, or one in a key control, weakens the report customers will read.
- Scope is chosen. Security is always included. Availability, confidentiality, processing integrity and privacy are optional. Tests mapped only to a category they did not choose can usually wait.
- The report describes the system. Resources outside the described system can often be scoped out, with the auditor's agreement.

## ISO 27001

- Certification runs in two stages. Stage 1 reviews the management system and documents. Stage 2 tests whether controls operate. After that come yearly surveillance audits.
- The Statement of Applicability lists which Annex A controls apply and why. A test for a control the company has excluded in that statement, with a justification, is not a gap. A test for a control marked applicable is.
- Failures show up as nonconformities, minor or major. A major one blocks certification until fixed. Missing or unapproved documents are a common cause, so documents matter as much as automated tests here: scope, risk assessment and treatment plan, internal audit, management review.
- An internal audit and a management review must have happened before stage 2. Both are long lead-time items.

## HIPAA

- There is no certificate. The output is an assessment or attestation against the Security Rule, and the real test is whether safeguards for protected health information are in place.
- Some implementation specifications are required and some are addressable. Addressable does not mean optional: the company must implement it, or document why it is not reasonable and what it does instead.
- Order tests by whether the resource touches protected health information. A failing encryption test on a system holding that data comes before the same test on an internal tool that does not.
- Business associate agreements with vendors that handle the data are a document item that is easy to miss.

## GDPR

- Also no certificate in the usual case. The tests support accountability: being able to show what personal data is processed, on what basis, and how it is protected.
- Document items carry most of the weight: records of processing, data processing agreements with vendors, a way to handle data subject requests, breach procedures.
- Technical tests matter where they protect personal data. Order them the same way as HIPAA: by whether the system holds personal data.

## Other frameworks

PCI DSS, HITRUST, CMMC, FedRAMP, NIST 800-171 and others have their own rules on scope, evidence and what a failure means. The triage method still applies. Say that this version does not cover that framework in detail, and that the assessor's reading governs.
