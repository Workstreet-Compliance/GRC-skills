# Reading severity scores

Checked against first.org and cisa.gov on 30 December 2026. If you can browse, check the live pages before quoting specifics, and say the date you checked.

## CVSS

The Common Vulnerability Scoring System is maintained by FIRST (https://www.first.org/cvss/).

- **Qualitative scale.** None 0.0, Low 0.1 to 3.9, Medium 4.0 to 6.9, High 7.0 to 8.9, Critical 9.0 to 10.0. The same bands apply in v3.1 and v4.0.
- **Versions differ.** The same weakness can score differently under v3.1 and v4.0. Check which version the report used before comparing scores across reports or years.
- **v4.0 has four metric groups:** Base, Threat, Environmental and Supplemental. A score should be labeled with the groups it used: CVSS-B (base only), CVSS-BT, CVSS-BE or CVSS-BTE. A base-only score assumes the worst case for threat and environment.
- **Severity is not risk.** FIRST says so directly: the base score describes the weakness, and the people who own the system are expected to add threat and environmental information to decide what to do.
- **Many pen test findings have no CVE.** Custom application flaws such as broken access control are scored by the tester. Read their vector and their reasoning, not only the number.

## The four exposure questions

CISA's Binding Operational Directive 26-04, "Prioritizing Security Updates Based on Risk" (issued 10 June 2026, https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk), tells US federal civilian agencies to set remediation timelines from four questions:

1. **Asset exposure.** Is the vulnerable asset publicly exposed?
2. **KEV status.** Is the vulnerability in CISA's Known Exploited Vulnerabilities catalog (https://www.cisa.gov/known-exploited-vulnerabilities-catalog)?
3. **Exploit automation.** Can an adversary automate all the steps needed to exploit it?
4. **Technical impact.** Does exploitation give partial or total control of the asset?

Notes for using this outside government:

- The directive binds federal civilian agencies only. For anyone else it is a well-reasoned model, not a requirement.
- It replaced two earlier directives, BOD 22-01 and BOD 19-02, which are revoked. Advice that still cites those as current is out of date.
- The directive's timelines sit in its Table 1. Read the live table before quoting any number of days. Do not quote timelines from memory.
- The approach comes from SSVC, the Stakeholder-Specific Vulnerability Categorization method (https://www.cisa.gov/stakeholder-specific-vulnerability-categorization-ssvc).
- For findings with a CVE, CISA publishes answers to questions 2 to 4 through its Vulnrichment program. For custom application findings you answer them from the report and the company's architecture.

## Other signals worth using

- **EPSS** (https://www.first.org/epss/) estimates the probability that a CVE will be exploited in the next 30 days. It applies only to findings with a CVE, and it is a probability across the internet, not a statement about this company.
- **Exploited during the test.** A finding the tester actually used to reach data outranks one that was only observed.
