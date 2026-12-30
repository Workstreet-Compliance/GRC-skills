# Workstreet GRC skills

Free AI skills for GRC and security teams, written and maintained by [Workstreet](https://www.workstreet.com). Each skill teaches an AI assistant to do one piece of GRC or security work.

| Skill | What it does | Version | More |
|---|---|---|---|
| [Vanta Test Fixer](vanta-test-fixer/) | Clear failing Vanta tests in the right order for your audit. | 0.2 | [Details](https://www.workstreet.com/ai-skills/vanta-test-fixer) |
| [SOC 2 Deal Unblocker](soc2-deal-unblocker/) | Answer a buyer who wants a SOC 2 report you don't have yet. | 0.1 | [Details](https://www.workstreet.com/ai-skills/soc2-deal-unblocker) |
| [First SOC 2 Planner](first-soc2-planner/) | Plan your first SOC 2: type, scope, cost, timeline and what to buy. | 0.2 | [Details](https://www.workstreet.com/ai-skills/first-soc2-planner) |
| [Policy Reality Check](policy-reality-check/) | Compare your written policies with what your company really does. | 0.2 | [Details](https://www.workstreet.com/ai-skills/policy-reality-check) |
| [FedRAMP 20x Readiness](fedramp-20x-readiness/) | Find out where you stand for FedRAMP 20x and what to do next. | 0.1 | [Details](https://www.workstreet.com/ai-skills/fedramp-20x-readiness) |
| [AI Governance Playbook](ai-governance-playbook/) | Practical guidance for using, building and selling AI securely. | 0.1 | [Details](https://www.workstreet.com/ai-skills/ai-governance-playbook) |
| [Cyber Risk Quantifier](cyber-risk-quantifier/) | Put a dollar range on a cyber or AI risk with a FAIR-based method. | 0.5 | [Details](https://www.workstreet.com/ai-skills/cyber-risk-quantifier) |
| [Cyber Risk Reporting](cyber-risk-reporting/) | Report cyber and AI risk to executives and the board. | 0.3 | [Details](https://www.workstreet.com/ai-skills/cyber-risk-reporting) |
| [Risk Register Builder](risk-register-builder/) | Build or repair a security and AI risk register, with owners and treatment decisions. | 0.1 | [Details](https://www.workstreet.com/ai-skills/risk-register-builder) |
| [Pen Test Report Explainer](pen-test-report-explainer/) | Turn a penetration test report into a fix order, tickets and wording for customers and auditors. | 0.1 | [Details](https://www.workstreet.com/ai-skills/pen-test-report-explainer) |
| [Framework Adder](framework-adder/) | Add ISO 27001 or HIPAA to a SOC 2 program: what carries over, what is new and the order of work. | 0.1 | [Details](https://www.workstreet.com/ai-skills/framework-adder) |
| [Vanta MCP Starter](vanta-mcp-starter/) | Connect an AI assistant to Vanta safely and get useful work from it in the first hour. | 0.1 | [Details](https://www.workstreet.com/ai-skills/vanta-mcp-starter) |
| [DSAR Inbox Manager](dsar-inbox-manager/) | Run a small company's privacy request inbox. | 0.1 | [Details](https://www.workstreet.com/ai-skills/dsar-inbox-manager) |

## Install

Download a skill as a zip from the [latest release](https://github.com/Workstreet-Compliance/GRC-skills/releases/latest). There is one zip per skill. Leave it zipped.

- **Claude:** open Plugins in the sidebar, choose Add, then upload the zip.
- **ChatGPT:** open Plugins, go to the Skills tab, choose Add, then "Upload from your computer". Skills are available on Business, Enterprise, Healthcare and Edu plans.
- **Grok:** open Skills and use Import to add the zip.
- **Claude Code and other coding agents:** unzip it and put the folder in the agent's skills directory, for example `.claude/skills/`.
- **Other assistants:** open the skill's `SKILL.md`, copy it and paste it into a chat.

Each skill's page on workstreet.com has the same steps.

## Versions

Each skill has its own version, stated at the end of its SKILL.md and in its CHANGELOG.md. Each version is tagged as `<skill>-v<version>`, for example `vanta-test-fixer-v0.2`. The "Release skill zips" workflow in the Actions tab adds the tags and publishes the zips.

## License

Apache License 2.0. See LICENSE, and the NOTICE file in each skill folder.

## Scope

These skills give practical guidance. They are not audit, legal or financial advice.
