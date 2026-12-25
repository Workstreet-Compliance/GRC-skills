# Track 1: AI you use

For governing the AI your company uses to run the business: tools employees use, AI features inside software you already buy, and internal agents and automations.

## Contents

1. What you are governing
2. Tools and data: the basic rule
3. What makes a tool approvable
4. AI inside software you already run
5. Reviewing a vendor's AI
6. Employee-owned AI
7. Internal agents
8. Human review of output
9. The acceptable-use policy
10. Evidence to keep
11. How this maps to the frameworks

## 1. What you are governing

Four things, in rough order of how often they are missed:

- **AI features inside existing software.** Your CRM, ticketing system, office suite and meeting tools have all added AI. Nobody bought an "AI tool", so nobody reviewed it.
- **Tools on personal accounts.** Employees using their own subscriptions for work.
- **Sanctioned AI tools.** The assistants and copilots the company pays for.
- **Internal agents and automations.** Workflows your own teams build that can read data and take actions.

An inventory that only lists the third category is not an inventory.

## 2. Tools and data: the basic rule

Most questions on this track reduce to one: can this data go into this tool? Answer it with two short lists and a table.

**Classify tools into three tiers.**

- **Approved.** Under contract, with data protections, managed through company accounts.
- **Limited.** Allowed for public or non-sensitive work only. No contract or weak terms.
- **Not allowed.** Terms or behavior that you cannot accept for any company data.

**Use the data classes you already have.** Public, internal, confidential, regulated. Do not invent a new scheme for AI.

**Then publish the table.**

| Data class | Approved tools | Limited tools | Not allowed |
|---|---|---|---|
| Public | Yes | Yes | No |
| Internal | Yes | No | No |
| Confidential, including customer data | Yes, where the contract covers it | No | No |
| Regulated (health, financial, government, children's) | Only tools specifically cleared for that data | No | No |

A cleared tool for regulated data means the specific legal instrument is in place, for example a business associate agreement for health data or the right authorization level for government data. Being "enterprise" is not enough.

People follow a one-page table. Put the names of the approved tools on it.

## 3. What makes a tool approvable

Check these before a tool goes on the approved list:

- **Training.** The vendor does not train models on your inputs or outputs, by contract, not by a setting someone could change.
- **Retention and deletion.** You know how long prompts and outputs are kept and can have them deleted.
- **Access control.** Single sign-on, company-managed accounts, and the ability to remove a user.
- **Admin visibility.** Usage logs and admin controls exist and someone at your company has them.
- **Subprocessors and model providers.** You know which model providers sit behind the tool and that the same terms flow down to them.
- **Connectors.** You know what the tool can reach once someone connects it to email, files or code, and you can limit it.
- **Assurance.** The vendor holds current security attestations, and can describe how its AI is governed.

If a tool fails on training or access control, it stays in the limited tier regardless of how good it is.

## 4. AI inside software you already run

When an existing vendor adds AI, treat it as a change to a system you already approved.

- Read the updated terms. New AI features often come with new data-use language.
- Find out whether the feature is on by default and who can turn it off.
- Check whether your data now goes to a new subprocessor.
- Add the feature to the inventory as its own entry, with an owner.

Ask your vendor managers to flag AI announcements from the tools they own. This is how most new AI enters a company.

## 5. Reviewing a vendor's AI

Add a short AI section to the vendor review you already run. Six questions cover most of it:

1. Do you train on our data, and can we see that in the contract?
2. Which models and model providers do you use, and do they receive our data?
3. How long do you keep prompts and outputs, and where?
4. How do you test the AI for security problems, including prompt injection and data leakage?
5. What happens when you change or replace a model?
6. What independent assurance do you hold for AI specifically?

For vendors selling agents, ask for evidence about the agent itself. A product-level certification such as AIUC-1 answers this directly. A company-level certification such as ISO 42001 tells you the vendor has a management system. Both are useful and they are not the same thing.

Scale the review to the risk. A grammar checker and an agent with write access to your systems should not get the same questionnaire.

## 6. Employee-owned AI

People use personal AI accounts for work because the tool is good and the approved option is slower, worse or missing. Banning it moves the use out of sight.

What works:

- Provide an approved tool that is at least as good for the common tasks.
- State plainly what personal tools may be used for. Public information and general questions are usually fine. Company data is not.
- Make requesting a new tool quick. A request that takes six weeks will be skipped.
- Look for usage through SSO logs, expense reports and browser extensions, and treat what you find as a list of unmet needs.

Pay particular attention to personal tools that connect to company email, calendars, files or code. A personal assistant with a connector to a work account is a data flow you have not approved.

## 7. Internal agents

An internal agent is software that can read data and take actions with some autonomy. Govern it like a new employee with system access, plus a few controls specific to AI.

- **Give it its own identity.** A named service identity, not a person's credentials and not a shared account.
- **Least privilege.** Access to the specific data and actions the task needs. Read-only where possible.
- **A named owner.** One person accountable for what it does.
- **Human approval for sensitive actions.** Sending external messages, moving money, changing access, deleting data, anything affecting a customer.
- **Assume inputs can be hostile.** An agent that reads email, web pages or documents can be given instructions through them. Limit what it can do after reading untrusted content.
- **Review its connections.** Every tool or server the agent can call is part of its access. Approve them the way you approve integrations.
- **Log what it does.** Actions, inputs and approvals, kept long enough to investigate.
- **A way to stop it.** Someone on call can disable it quickly.

If the agent touches customer data or makes decisions about customers, read `build-track.md` as well.

## 8. Human review of output

Decide in advance where a person must check the output. Leaving it to individual judgment means it will be skipped under time pressure.

Require review when the output:

- Goes to a customer, regulator or the public.
- Feeds a decision about a person: hiring, pay, credit, access to a service.
- Becomes part of a legal, financial or security record.
- Is code going to production.

The reviewer is accountable for the result. "The AI wrote it" is not a defense your company can use.

Decisions about people deserve extra care. Several laws regulate automated decisions in employment, credit and similar areas, and the requirements differ by jurisdiction. Check the current requirements in each jurisdiction before deploying AI in these uses.

## 9. The acceptable-use policy

Keep it to one or two pages. It needs:

1. Which tools are approved, by name, and where the current list lives.
2. The data table from section 2.
3. When human review is required.
4. Rules for personal tools and connectors.
5. How to request a new tool or use case.
6. Who to tell when something goes wrong.

Leave out definitions of AI, statements of principle and anything that would be true of any technology. Longer documents can sit behind it for the people who need them.

## 10. Evidence to keep

An auditor or customer will ask for proof, so collect it as you go:

- The inventory, with owners and review dates.
- Vendor contracts and the AI terms in them.
- Risk and impact assessments for higher-risk uses, with sign-off.
- Access logs for approved tools.
- Training records.
- Tool requests and the decisions made.
- Incidents and what was done about them.

## 11. How this maps to the frameworks

- **ISO 42001** expects a policy, defined roles, an inventory, risk and impact assessment, controls over how AI systems are used, and oversight of third parties. Everything above produces that evidence.
- **NIST AI RMF**: the inventory and classification are Map, the assessments are Measure, the controls and reviews are Manage, and ownership and policy are Govern.
- **EU AI Act**: as a deployer you are expected to make sure staff have enough AI literacy for what they do. For high-risk systems, deployers also have duties around following the provider's instructions, human oversight, monitoring and record-keeping. Verify dates and scope before stating them.

This file does not map the frameworks requirement by requirement.
