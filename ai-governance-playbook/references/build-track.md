# Track 2: AI you build and sell

For governing AI that is part of your product or service: models, features and agents that reach your customers.

## Contents

1. When you are on this track
2. Know your role
3. Classify each feature
4. Document each feature
5. The model supply chain
6. Safeguards for agents
7. Testing
8. Releases and model changes
9. Incidents
10. What customers will ask for
11. Certification
12. How this maps to the frameworks

## 1. When you are on this track

You are on it if customers interact with AI in what you sell, or if AI shapes what your product does for them. That includes:

- Features built on a third-party model through an API. You did not train it, and you are still the one who put it in front of customers.
- Agents that act for your customers inside your product or theirs.
- Models you train or fine-tune.
- Internal systems that make or shape decisions about your customers.

The difference from the use track is who carries the risk. Here your customers do, and they will hold you to account for it.

## 2. Know your role

Regulation assigns duties by role, so settle yours first.

- **Provider.** You develop an AI system, or have one developed, and offer it under your name. Most duties sit here.
- **Deployer.** You use an AI system in your own operations. Your customers are usually deployers of what you sell.
- **Model provider.** You supply a general-purpose model that others build on. This carries its own obligations, separate from those for systems.

Most software companies building on third-party models are providers of an AI system and customers of a model provider. Write that down, per product. It decides which obligations are yours, which belong upstream, and which you must pass down to customers through documentation and instructions.

## 3. Classify each feature

Do this per feature, not per product. One product can hold a low-risk drafting feature and a high-risk decision feature.

For each feature, record:

- **Intended use.** What it is for, and what it is not for.
- **Who is affected.** Your customer's staff, their customers, the public.
- **What it influences.** Content, recommendations, or decisions about people.
- **Autonomy.** Does it suggest, or does it act? If it acts, on what, and can the action be undone?
- **Data.** What it receives, including anything regulated.

Then place it against the rules that scale with risk. The EU AI Act sorts uses into prohibited practices, high-risk systems, uses with transparency duties, and everything else. High-risk covers areas such as employment, education, credit, essential services and critical infrastructure. US state laws target some of the same areas in different ways. Verify what currently applies, and when, before stating it.

Two outcomes matter most. If a feature lands near a prohibited practice, stop and get counsel involved. If it lands in a high-risk area, plan for a heavier set of duties and a longer timeline, and decide deliberately whether to build it.

## 4. Document each feature

Keep one short record per feature. It becomes the source for customer answers, audits and regulatory documentation, so it saves time every time someone asks.

- Intended use and known limits
- Models used and who provides them
- Data sources, and whether customer data is used for training
- How it was tested and the results
- How a person can oversee, correct or override it
- Safeguards in place
- Owner, and a change log

Write it when the feature is designed and update it at each release. Reconstructing it later costs far more.

## 5. The model supply chain

If you build on someone else's model, part of your risk is theirs.

- **Read the upstream terms.** What the model provider does with your customers' data, what uses it prohibits, and what it promises about availability and change.
- **Pass through what you must.** If the model provider restricts certain uses, your own terms need to restrict them too.
- **Decide your position on customer data and training.** Customers ask this first. The answer most enterprise buyers expect is that their data is not used to train models without explicit agreement. Put it in the contract.
- **Plan for model change.** Models are updated and retired on the provider's schedule. Know how you find out, how you retest, and what you fall back to.
- **Keep tenants separate.** One customer's data must not appear in another's output, whether through shared context, caches, retrieval indexes or fine-tuned weights.

## 6. Safeguards for agents

An agent that takes actions needs controls beyond those for a feature that produces text.

- **Identity and permissions.** The agent acts under a defined identity with the least access the task needs, scoped per customer.
- **Limits on actions.** Define which tools it can call, on what, and how often. Set spending, volume and rate limits.
- **Human approval for sensitive actions.** Payments, external communications, access changes, deletions, anything hard to reverse. Let customers configure the threshold.
- **Handling untrusted input.** Content the agent reads can contain instructions. Separate what it is told by the user from what it reads, and restrict what it may do after processing external content.
- **Output controls.** Filters for harmful content, leaked secrets and personal data where the use calls for it.
- **Logging.** Record inputs, tool calls, approvals and outputs in a form the customer can audit.
- **A stop control.** Both you and the customer can halt the agent quickly.
- **Third-party tools and servers.** Every external tool the agent can reach extends its attack surface. Vet them and pin what is allowed.

## 7. Testing

Test for the ways AI fails, in addition to the ways software fails.

- **Quality for the intended use.** Accuracy, and the rate of confident wrong answers, measured on realistic cases. Set a bar before release.
- **Adversarial testing.** Prompt injection, jailbreaks, attempts to extract other customers' data or system instructions, and attempts to make an agent take unauthorized actions.
- **Harmful output.** Content your product should never produce, given who uses it.
- **Fairness, where decisions about people are involved.** Check outcomes across the groups the law protects.

Run the tests before release, again whenever the model or the prompts change, and on a schedule. Keep the results. For higher-risk products, have an independent party test as well, because buyers and certification schemes increasingly expect it.

## 8. Releases and model changes

A new model version, a changed system prompt and a new tool connection are all changes to the product, even when no code changes.

- Put them through change management.
- Rerun the test set and compare against the previous results.
- Tell customers about changes that alter behavior in ways they would care about.
- Be able to roll back.

## 9. Incidents

Extend your incident process to cover AI failures. These count:

- Harmful or seriously wrong output that reached a customer.
- An agent taking an action it should not have.
- Data from one customer exposed to another.
- A successful prompt injection or jailbreak in production.
- A safeguard that was found not to be working.

Define severity, who is notified and how fast. Check whether a contract or a law requires you to notify customers or a regulator. Some regimes require reporting of serious incidents involving high-risk systems.

## 10. What customers will ask for

Enterprise buyers now ask about AI in security reviews. Have these ready:

- A plain description of where AI is used in the product and which models are behind it.
- Your position on training with customer data.
- Data flow, retention and deletion for prompts and outputs.
- How the AI is tested, and a summary of recent results.
- What controls the customer has: turning features off, approval thresholds, logs.
- Your incident process.
- The assurance you hold.

Publish what you can on a trust page. It shortens sales cycles and reduces one-off questionnaires.

Tell end users when they are dealing with AI, and label generated content where the law requires it. This is one of the more widely shared requirements across jurisdictions.

## 11. Certification

Two certifications answer two different customer questions.

**ISO 42001** shows the company has a management system for AI. Include the product in scope. It is the right first step for most builders, and much of the work is shared with ISO 27001.

**AIUC-1** shows that specific agents meet a set of safeguards and have been tested against them. A certificate covers named agents or products and depends on technical testing repeated through the year. The standard is revised quarterly, so work from the current version and record which version you were assessed against.

Readiness for AIUC-1 usually runs in this order:

1. Scope: which agents, which uses.
2. Gap review against the current version.
3. Close gaps in safeguards and documentation.
4. Technical testing.
5. Audit by an accredited assessor.

Sections 3 through 9 above produce most of the evidence both certifications ask for.

## 12. How this maps to the frameworks

- **ISO 42001**: the feature records, impact assessments, lifecycle controls, data management and customer information in this file correspond to its controls for organizations that develop or provide AI systems.
- **AIUC-1**: sections 6 and 7 line up with its requirements on security, safety, reliability, data and privacy, and accountability.
- **NIST AI RMF**: classification is Map, testing is Measure, safeguards and incident handling are Manage.
- **EU AI Act**: provider duties for high-risk systems include risk management, data governance, technical documentation, logging, human oversight, accuracy and robustness, and post-market monitoring. This file is organized so the records it produces feed those requirements.

This file does not map the frameworks requirement by requirement.
