# AI risk scenarios

Read this when the risk involves AI: tools employees use, AI inside vendor products, models or features the company builds, or agents acting on company systems.

AI risk is sized the same way as any other: a scenario, a frequency range, a loss range. What changes is the list of scenarios, some of the routes, and how little history there is to draw on.

## The FAIR Institute's approach

The FAIR Institute publishes an approach for AI risk called FAIR-AIR. Its playbook has five steps: contextualise, identify risk scenarios, quantify them, prioritise and treat, and decide. It sorts generative AI exposure into five vectors. The names below are the Institute's. The one-line readings are ours, so check the current playbook on fairinstitute.org for the Institute's own definitions before quoting them, and look for updates, since this area moves quickly.

| Vector | Plain reading |
|---|---|
| Shadow GenAI | Employees using AI tools the company has not approved or cannot see |
| Creating your own foundational LLM | Building and training a model yourself |
| Hosting on LLMs | Building your own application on top of someone else's model |
| Managed LLMs | Using a vendor's AI product or an AI feature inside a product you already buy |
| Active cyber attack | Attackers using AI against you, or attacking your AI systems |

Use the vectors to check coverage: which of the five apply to this company, and is there a scenario for each one that does. Most companies are exposed through the first, third, fourth and fifth. Few train their own foundation model.

For the categories of AI harm beyond security, such as bias, safety and transparency, the NIST AI Risk Management Framework is the usual reference. Use it to find scenarios this file does not list.

## Scenario starters

Adapt each to the company's asset and use. No figures are given. Estimate for the company in front of you.

**AI the company uses**

| Scenario | Loss kinds to ask about | What usually drives the size |
|---|---|---|
| An employee puts [confidential or customer data] into an unapproved AI tool, and it is retained or used outside the company's control | Response, fines and judgments, competitive advantage | Type of data, the tool's terms on retention and training, contract commitments to customers |
| A vendor's AI feature processes [customer data] in a way the company's contracts or notices do not allow | Fines and judgments, reputation, response | What customers were told, what contracts say about subprocessors and AI |
| Staff rely on a wrong AI output in [a decision or deliverable] and it reaches a customer or a filing | Response, fines and judgments, reputation | Whether a person reviews the output, what the output is used for |
| An AI vendor the business depends on is unavailable or changes its model, and [process] degrades or stops | Productivity | How much of the process has no manual fallback |

**AI the company builds or runs**

| Scenario | Loss kinds to ask about | What usually drives the size |
|---|---|---|
| A prompt injection in [input the system reads] makes a customer-facing assistant disclose [data from other customers or internal systems] | Response, fines and judgments, reputation | What the assistant can retrieve, how tenants are separated |
| An AI feature gives a customer wrong or harmful output and the customer acts on it | Fines and judgments, reputation, response | The use case, disclaimers and human review, contract liability terms |
| A model makes or informs decisions about people in [hiring, lending, pricing, access] and produces a biased or unexplainable result | Fines and judgments, reputation | Laws that apply to that decision, volume of decisions, ability to explain them. Legal reach goes to counsel |
| Training or retrieval data includes [material the company had no right to use, or personal data] | Fines and judgments, replacement (retraining or rebuilding) | Where the data came from, whether it can be removed |
| An attacker extracts or manipulates the model, its system prompt or its retrieval data | Competitive advantage, response | What is exposed, how much of the product's value sits there |

**Agents acting on systems**

| Scenario | Loss kinds to ask about | What usually drives the size |
|---|---|---|
| An agent with tool access takes an action nobody authorised: deletes, sends, pays, changes configuration | Productivity, replacement, response, sometimes direct money lost | What the agent's credentials allow, whether destructive actions need approval, ability to roll back |
| Content the agent reads (a ticket, an email, a web page, a document) instructs it to exfiltrate data or misuse a tool | Response, fines and judgments, reputation | What the agent can read and where it can send, whether inputs from outside are separated from instructions |
| An agent is connected to a tool or server that is malicious or compromised | Response, fines and judgments | How connections are approved, what data passes through |
| An agent runs under a person's full permissions and reaches data that person's role should not combine | Response, fines and judgments | Scope of the delegated permissions, logging of what the agent did |
| An agent loops or scales unexpectedly and runs up cost or floods a downstream system | Productivity, direct cost | Spend limits, rate limits |

## Estimating when there is no history

AI scenarios rarely have years of incident data. That makes ranges wider. It does not make estimation impossible.

- **Count the exposure.** How many employees use AI tools, how many agent actions run a day, how many customer conversations the assistant has. Frequency scales with these, and the company can usually count them.
- **Use the nearest non-AI scenario for loss size.** A customer data disclosure through an assistant costs about what the same disclosure costs through any other route. The AI part changes how often, more than how much.
- **Test the system.** Results from red-team exercises, prompt injection testing or an agent permission review are evidence for the share of attempts that get through. Ask if any exist.
- **Use near misses.** Blocked uploads, flagged prompts, and agent actions that were stopped or reverted are frequency data.
- **Say the range is wide and why.** Then show which single piece of evidence would narrow it most. That is often a more useful output than the number.

## Treatments to consider

Place each one on the input it changes.

- **Fewer attempts get through:** approved tools with enterprise terms, blocking or monitoring unapproved ones, least-privilege credentials for agents, approval steps for destructive actions, separating untrusted input from instructions, testing before release.
- **Smaller loss per event:** limiting what data an assistant or agent can reach, tenant separation, spend and rate limits, logging that allows fast scoping, tested rollback.
- **Lower chance or size of outside reaction:** contract terms and customer notices that match actual AI use, human review of consequential outputs, an inventory and approval record that shows the use was governed.

If an AI governance skill is installed, use it for the policy and control detail behind these.
