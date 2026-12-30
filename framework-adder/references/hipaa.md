# HIPAA for a company that has SOC 2

Checked on 30 December 2026 against hhs.gov. HIPAA is law, and this file is not legal advice. Tell the person to confirm how the rules apply to them with counsel.

## Check the rule status before quoting requirements

Two rulemakings matter, and web pages often get their status wrong.

- **Security Rule.** On 27 December 2024 HHS issued a proposed rule to strengthen the Security Rule (published in the Federal Register on 6 January 2025). Among other things it would remove the distinction between required and addressable specifications and make encryption and multi-factor authentication explicit requirements. As of the check date, HHS's page still describes it as a proposed rule and says the current Security Rule remains in effect. Many web pages describe these proposals as final. Read https://www.hhs.gov/hipaa/for-professionals/security/hipaa-security-rule-nprm/index.html and say what it shows on the day you check.
- **Privacy Rule.** On 16 November 2026 HHS issued a final rule changing the Privacy Rule, including a shorter time to respond to individuals' requests for their records and other changes to the right of access. HHS states it takes effect 60 days after publication. Compliance dates may differ from the effective date. Read https://www.hhs.gov/hipaa/for-professionals/privacy/2026-privacy-final-rule/index.html before stating a deadline.

Whatever the status, advise building to the stricter position where it is cheap to do so. Encryption and multi-factor authentication for systems holding health data are expected by buyers already.

## Who must comply

- **Covered entities:** health plans, health care clearinghouses and most health care providers.
- **Business associates:** anyone who creates, receives, maintains or transmits protected health information on behalf of a covered entity. A software company whose product stores a hospital's patient data is one.
- **Subcontractors** of a business associate that handle the data are business associates too.
- Health-related data collected directly from consumers, with no covered entity involved, may fall outside HIPAA and under other laws. Counsel decides.

## There is no certificate

HHS does not certify anyone, and no certification is recognized by the government. The company asserts its own compliance and supports it with evidence. Never write "HIPAA certified".

## What SOC 2 work carries over

- Access control, unique user IDs, authentication
- Audit logging and review
- Encryption in transit and at rest
- Incident response
- Backup and recovery
- Vendor management
- Security training
- Device and media handling

## What is new

| Requirement | Where | What to build |
|---|---|---|
| Business associate agreements | 45 CFR 164.502(e), 164.504(e) | A signed agreement with each covered entity customer, and with every subcontractor and cloud provider that touches the data. Confirm the cloud services in use are ones the provider covers under its agreement. |
| Risk analysis | 164.308(a)(1)(ii)(A) | An accurate and thorough assessment of risks to electronic protected health information, across every system that holds it. The existing risk register is a start, not a substitute. This is the item regulators most often find missing. |
| Security official | 164.308(a)(2) | A named person responsible for the Security Rule program. |
| Data inventory | Underpins the risk analysis | Where protected health information enters, where it is stored, who can reach it, where it leaves. |
| Workforce sanctions | 164.308(a)(1)(ii)(C) | A policy applying sanctions to staff who break the rules. |
| Addressable specifications | 164.306(d) | For each one: implement it, or document why it is not reasonable and what is done instead. Addressable does not mean optional. |
| Contingency plan | 164.308(a)(7) | Data backup, disaster recovery and emergency mode operation plans. |
| Evaluation | 164.308(a)(8) | A periodic technical and nontechnical evaluation. |
| Breach notification | 164.400 to 164.414 | A process to assess incidents and notify. A business associate notifies the covered entity without unreasonable delay and no later than 60 days after discovery. Agreements usually demand much faster. |
| Privacy Rule duties | Through the agreement | Use and disclose the data only as the agreement allows, apply the minimum necessary standard, and support individuals' rights such as access. |
| Documentation | 164.316(b) | Policies and records kept for six years. |

## How companies show it to buyers

- The signed business associate agreement.
- The risk analysis, or a summary of it.
- A third-party report. Common forms are a SOC 2 examination that also reports on HIPAA criteria (often called SOC 2+), a HIPAA assessment by an independent firm, or HITRUST certification. Each is evidence from a private party. None is a government certification.

## Order of work

1. Confirm the company is a business associate, and for which customers and data.
2. Map where the data goes.
3. Get agreements in place downstream: cloud provider and subcontractors first, because the company cannot sign upstream honestly without them.
4. Do the risk analysis against that map.
5. Close the technical gaps the analysis finds.
6. Write the HIPAA-specific policies and name the security official.
7. Train staff and test the breach process.
8. Decide on a third-party report, and ask the existing SOC 2 auditor whether HIPAA criteria can be added to the next examination.
