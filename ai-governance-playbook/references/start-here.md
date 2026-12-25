# Start here

For someone beginning an AI governance program, choosing a framework, or asking what to do first.

## Contents

1. The two jobs
2. Pick your anchors
3. How the frameworks fit together
4. What regulation adds
5. The first 90 days
6. Where you should be at day 90
7. Common mistakes

## 1. The two jobs

AI governance is two jobs that are easy to blur.

**Job one: govern the AI you use.** Your employees use AI tools, your vendors have added AI features to software you already run, and your teams are building internal agents. The risk here is mostly about your data, your decisions and your people: what goes into these tools, what comes out, and who is accountable when the output is wrong.

**Job two: govern the AI you build and sell.** If AI is part of your product or service, your customers carry the risk of what you ship. They will ask you to prove it is safe, secure and reliable, and regulators assign you duties as the party that put it on the market.

Most companies start with job one because it is already happening whether or not anyone approved it. Any company with AI in its product has both jobs from day one.

Work out which applies before doing anything else. The controls, the evidence and the certifications are different.

## 2. Pick your anchors

You need one framework to organize the work. Without one, teams end up answering every questionnaire and every new law from scratch.

**For the organization: ISO/IEC 42001.** It is a management system standard for AI, built the same way as ISO 27001. It covers how the company decides, assigns ownership, assesses risk and impact, and improves over time, and it applies whether you use AI, build it, or both. Two reasons to choose it:

- It is certifiable. A customer or regulator can ask for the certificate, and an accredited body stands behind it.
- If you already run ISO 27001, most of the structure is in place. You are extending a system, not starting a new one.

**For the product: AIUC-1.** It is a standard for AI agents, covering data and privacy, security, safety, reliability, accountability and societal risk. A certificate is scoped to specific agents or products and depends on technical testing that repeats through the year. Choose it when you sell agents, or products with agent behavior, to enterprise buyers who want proof about the product itself and not only about your company.

**As the on-ramp: NIST AI RMF.** It is free, voluntary, and organized around four functions: Govern, Map, Measure, Manage. It is not certifiable. Use it to structure early work, especially risk identification, when you are not ready to commit to a certification. Work done under the AI RMF carries over to ISO 42001.

A simple rule:

| Your situation | Anchor |
|---|---|
| You use AI, and nobody is asking for proof yet | NIST AI RMF now, ISO 42001 later |
| You use AI, and customers or regulators want assurance | ISO 42001 |
| You build and sell AI features | ISO 42001 |
| You build and sell agents to enterprises | ISO 42001 for the company, AIUC-1 for the product |

## 3. How the frameworks fit together

They answer different questions, so they stack.

- **ISO 42001** asks whether the company has a working system for managing AI.
- **AIUC-1** asks whether this agent has the safeguards it needs, and whether they hold up under testing.
- **NIST AI RMF** gives a method for finding and treating AI risk. It feeds either of the above.
- **SOC 2, ISO 27001, FedRAMP and similar** still cover the security of the systems the AI runs on. AI governance sits on top of them and does not replace them.

On the use track, AIUC-1 shows up in a different way: as evidence you can ask an agent vendor for.

This file does not map the frameworks requirement by requirement.

## 4. What regulation adds

Frameworks are voluntary. Laws are not. Two things to understand at the start.

**Obligations follow your role.** The EU AI Act assigns different duties to the provider, who develops an AI system and puts it on the market, and the deployer, who uses it. This lines up with the two jobs above. Your role can change: if you put your name on someone else's high-risk system or substantially modify it, you can take on the provider's duties.

**Obligations follow the use case.** Most rules scale with risk. A drafting assistant and a system that screens job applicants are treated very differently. An inventory of use cases, with each one classified, is the foundation for every regulation you will face.

US state laws vary in what they target: some focus on prohibited uses, some on automated decisions about people, some on developers of the largest models. Dates and requirements change often. Do not rely on memory for them. Verify them before stating them.

A sound ISO 42001 program does not make you compliant with any law by itself. It gives you the inventory, risk assessments, ownership and records that every one of these laws expects, so each new requirement becomes a mapping exercise.

## 5. The first 90 days

Sized for a company of a few hundred people. Smaller companies can compress it. Larger ones run the same sequence per business unit.

### Days 1 to 30: find out what you have

- **Name an owner.** One accountable person, with a small working group from security, legal, engineering and the business. Without an owner, nothing below holds.
- **Build the inventory.** List the AI tools in use, the AI features inside existing software, and anything AI in your own product. Include what employees use on personal accounts. Ask people directly, and check expense reports, SSO logs and browser extensions.
- **Classify each use.** For each entry: what data it touches, what decisions it influences, who is affected, and which track it is on.
- **Stop the obvious problems.** If regulated or customer data is going into tools with no contract or data protections, fix that now. Do not wait for the policy.

### Days 31 to 60: set the rules

- **Write a short acceptable-use policy.** One or two pages on which tools are approved, which data can go where, and when a person must review the output. People follow short rules.
- **Give people an approved path.** Most shadow AI exists because the sanctioned option was missing or worse. Provide a good tool with proper terms, and a quick way to request a new one.
- **Set a vendor review standard.** Decide what you ask any vendor about AI: training on your data, retention, subprocessors, model providers, and what assurance they hold.
- **Run risk and impact assessments** on the higher-risk uses from your inventory. Record the decision and who made it.
- **Build track only:** document each AI feature's intended use, limits, data sources and model dependencies, and decide which safeguards and tests it needs before release.

### Days 61 to 90: make it provable

- **Turn rules into controls that leave records.** Access through SSO, logging on approved tools, a ticket trail for new tool requests, sign-off on assessments.
- **Train people.** Short and specific to their role. Keep attendance records.
- **Set the review rhythm.** A quarterly review of the inventory and open risks, with a report to leadership.
- **Decide on certification.** With the inventory and controls in place, you can see the gap to ISO 42001 and whether a customer or market need justifies it this year.
- **Build track only:** start adversarial testing of agents, define incident handling for AI failures, and prepare the customer-facing summary of how the product is governed. If enterprise buyers are asking, scope an AIUC-1 readiness review.

## 6. Where you should be at day 90

You can answer these without preparation:

- What AI do we use and build, and who owns each use?
- What data goes into it, and under what terms?
- Which uses are higher risk, and what did we decide about them?
- What are employees allowed to do, and how do we know they are doing it?
- What would we hand a customer or auditor tomorrow?

If you can, you have a program. Certification then becomes a matter of formalizing and auditing what exists.

## 7. Common mistakes

- **Starting with the policy.** A policy written before the inventory describes a company that does not exist. Find out what is happening first.
- **Banning tools.** Bans move usage to personal accounts where you cannot see it. Approved alternatives work better.
- **Treating it as a security project only.** Legal, HR and product own real parts of this. Security should lead or co-lead, with them at the table.
- **Assuming the vendor has it handled.** A vendor's certification covers the vendor's side. How you configure and use the tool is yours.
- **Waiting for the law to settle.** It will keep changing. The inventory, ownership and records are needed under every version, so the early work is not wasted.
- **Forgetting the product.** Companies with solid internal AI rules often have nothing written about the AI they ship. Customers ask about that first.
