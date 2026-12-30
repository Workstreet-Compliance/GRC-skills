# What each framework expects from a pen test

Checked on 30 December 2026. Rules change. If you can browse, check the source before quoting a requirement, and say the date you checked. Always tell the person their auditor or assessor has the final say.

## SOC 2

- The Trust Services Criteria do not require a penetration test by name. CC4.1 lists penetration testing as one example of the evaluations a company can use to check that controls work, and CC7.1 covers detecting vulnerabilities.
- In practice most auditors expect one for a product that holds customer data, and most enterprise buyers ask for one.
- What an auditor typically looks for: a test performed in or near the period, a scope that covers the system in the report, findings tracked to closure within the time limits the company's own policy sets, and retest evidence for what was fixed.
- An open finding is not automatically an exception. An untracked finding, or one that has blown through the company's own stated time limit with no acceptance on file, often is.
- If the company's policy promises annual testing or fix times by severity, the auditor will test against those words. Check the policy.

## ISO 27001:2022

- No clause requires a penetration test by name. Annex A control 8.8 (management of technical vulnerabilities) and 8.29 (security testing in development and acceptance) are where a test is usually cited as evidence, and 8.34 covers protecting systems during audit testing.
- If the Statement of Applicability or the risk treatment plan names penetration testing as a control, the certification body will expect to see it done as described.

## PCI DSS v4.0.1, Requirement 11.4

This one is prescriptive. Confirm the details against the standard at https://www.pcisecuritystandards.org/.

- 11.4.1: a defined, documented methodology covering the whole cardholder data environment perimeter and critical systems, with application-layer and network-layer testing, and retention of results and remediation records for at least 12 months.
- 11.4.2 and 11.4.3: internal and external testing at least once every 12 months and after any significant infrastructure or application change.
- 11.4.4: exploitable vulnerabilities and security weaknesses are corrected in line with the company's risk assessment, and testing is repeated to verify the corrections.
- 11.4.5: where segmentation is used to reduce scope, segmentation controls are tested at least once every 12 months and after changes.
- 11.4.6: service providers test segmentation at least once every six months.
- 11.4.7: multi-tenant service providers support their customers' external penetration testing.
- The tester must be a qualified internal resource or a qualified external third party, with organizational independence. They do not need to be a QSA or an ASV.

## HIPAA

- The Security Rule in force does not name penetration testing. It requires a risk analysis and a periodic technical and nontechnical evaluation (45 CFR 164.308(a)(1) and 164.308(a)(8)), and a pen test is commonly used as part of both.
- A proposed update to the Security Rule, issued by HHS on 27 December 2024, would require penetration testing at least once every 12 months. As of the check date HHS still lists it as a proposed rule and says the current rule remains in effect. Many web pages describe the proposal as final. Check https://www.hhs.gov/hipaa/for-professionals/security/ before saying what is required.

## FedRAMP

- FedRAMP has its own Penetration Test Guidance and expects testing by an accredited assessor. Do not apply the commercial advice in this skill to a FedRAMP test. Workstreet's fedramp-20x-readiness skill covers where a company stands for FedRAMP.

## Customers

- Buyers usually ask for a summary or attestation letter dated within the last 12 months. Some ask for the full report under a confidentiality agreement. A few require a named methodology or a tester with specific credentials. Read the customer's exact request before answering.
