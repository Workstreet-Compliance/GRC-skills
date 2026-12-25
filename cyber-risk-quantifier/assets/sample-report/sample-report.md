# Risk analysis: customer data sent out by an AI assistant

> **Sample report.** Larkfield Software is a fictional company. Every person, figure, source and result here was invented to show what the cyber risk quantifier skill produces. Do not reuse any number from this report in a real analysis. The inputs are in `input.json`, and the results are the real output of `scripts/fair_sim.py` run on them.

Prepared 12 January 2027 for Dana Okafor, Chief Operating Officer. Estimates supplied by Priya Raman, Head of Security, except where the inputs table names another source.

## Decision and recommendation

The decision is how to reduce the risk that an employee's AI assistant is tricked into sending customer data outside the company, and whether a paid control layer is worth buying for it.

Remove send and write ability from AI connectors for most staff. That cuts the expected loss from about $62,000 to about $14,000 a year and costs $5,000 to $40,000 a year in lost convenience, so it pays for itself across the whole cost range. The paid control layer reduces the loss a little further, to about $7,500 a year, but costs $40,000 to $90,000 and does not pay for itself on this scenario alone unless it comes in near the bottom of that range.

The decision belongs to the COO as owner of customer operations. Security recommends and records.

## Scenario

Hidden instructions in an email, shared document or web page that an employee's AI assistant reads cause it to send customer data outside Larkfield through a connected tool.

- **Asset:** customer data reachable through the assistant's email and file connectors.
- **Threat:** an outside party who plants the instructions.
- **Route:** content the assistant reads while a connector that can send or write is turned on.
- **Effect:** loss of confidentiality.

This updates risk R-31 in the register, "Unauthorised disclosure of customer data through AI tools", which was rated Possible and Medium without supporting figures.

## Result

In about three years out of four this does not happen. There is roughly a one in four chance (27%) of at least one event in a year. A typical event costs about $150,000 and a bad one about $390,000.

- **Average year:** about $62,000 in loss. This is an average over many possible years and is useful for comparing options. No single year looks like it.
- **Bad year (one in ten):** about $240,000 or more.
- **What drives it:** lost renewals are about 41% of the loss, response cost 29%, contract claims 26% and lost productivity 4%.

On Larkfield's risk scale:

| Stage | Likelihood | Impact |
| --- | --- | --- |
| Inherent risk (today) | Possible (27% chance in a year) | Medium for a typical event, High for a bad one |
| Residual risk (send and write removed) | Unlikely (7% chance in a year) | Medium for a typical event, High for a bad one |

The controls reduce how often the event happens. They do not change what one event costs, so the impact rating stays the same.

## Options compared

| | Do nothing | Remove send and write from connectors | Control layer with approval on sends |
| --- | --- | --- | --- |
| Chance of an event in a year | 27% | 7% | 4% |
| Average loss per year | $62,000 | $14,000 | $7,500 |
| Reduction in average loss | | $48,000 | $54,000 |
| Cost per year | $0 | $5,000 to $40,000 | $40,000 to $90,000 |
| Net per year, on average | | +$8,000 to +$43,000 | -$36,000 to +$14,000 |
| Pays for itself up to | | $48,000 a year | $54,000 a year |

Moving from the first option to the control layer buys about $6,500 a year of further reduction for about $44,000 a year of further cost.

The control layer would also reduce scenarios this analysis did not size: an agent taking an action nobody authorised, and a connection to a malicious or compromised tool. If those are sized and prove material, the comparison should be run again with them included.

Removing send and write has a cost this analysis could only estimate roughly: the time staff lose doing by hand what the assistant did for them. Sales and support leads should confirm the $5,000 to $40,000 range before the change is made.

## What the answer rests on

Two inputs move the result more than the rest, and both have some evidence behind them.

- **Share of attempts that get through.** Estimated at 1% to 20%, most likely 5%. The most likely value comes from an internal test in November 2026 in which 2 of 40 planted instructions led to an outbound send. Forty trials is a small sample, which is why the range is wide.
- **Attempts per year.** Estimated at 1 to 12, most likely 4. The email security tool flagged 4 messages carrying hidden instructions in 2026. That counts email only, so the true figure is probably higher.
- **Customers affected per event.** Estimated at 1 to 40, most likely 5. This is judgment, based on how many customers' files a typical account manager can reach.

The table holds each input at its low end and then its high end, with the others left at their ranges, and shows the average loss per year at each.

| Input | Low end | Average loss per year | High end | Average loss per year |
| --- | --- | --- | --- | --- |
| Share of attempts that get through | 1% | $8,500 | 20% | $180,000 |
| Attempts per year | 1 | $13,000 | 12 | $150,000 |
| Customers affected per event | 1 | $39,000 | 40 | $140,000 |
| Share of notified customers who leave | 0% | $37,000 | 30% | $100,000 |
| Contract claims per event | $10,000 | $48,000 | $250,000 | $97,000 |
| Revenue per customer per year | $20,000 | $46,000 | $120,000 | $95,000 |
| Response cost per event | $15,000 | $48,000 | $150,000 | $92,000 |
| Chance customers must be notified | 40% | $47,000 | 90% | $81,000 |

The recommendation holds across most of this table. Removing send and write pays for itself at its likely cost of $15,000 unless one of the top two inputs sits at the very bottom of its range. The control layer pays for itself only when one of the top three inputs is toward its high end.

## What would change it

Rerun the analysis when any of these arrives.

- A larger injection test. Two hundred trials in place of forty would narrow the top input considerably.
- A count of injected content arriving through shared documents and web pages, not only email.
- A near miss or incident, at Larkfield or at a comparable company.
- A quoted price for the control layer.
- Sizing of the other agent scenarios the control layer would cover.
- A change in which connectors are approved or what they are allowed to do.

## Appendix: inputs

| Input | Low | Most likely | High | Source | Confidence |
| --- | --- | --- | --- | --- | --- |
| Attempts per year | 1 | 4 | 12 | Email security logs, 2026: 4 flagged messages | Medium. Email only |
| Share of attempts that get through | 1% | 5% | 20% | Internal injection test, November 2026: 2 of 40 | Medium. Small sample |
| Response cost per event | $15,000 | $40,000 | $150,000 | Incident response retainer rates and the cost of the 2025 phishing incident | Medium |
| Lost productivity per event | $0 | $5,000 | $20,000 | P. Raman's judgment | Low |
| Chance customers must be notified | 40% | 60% | 90% | P. Raman's judgment. Connector logs do not always show what was sent | Low |
| Customers affected per event | 1 | 5 | 40 | P. Raman's judgment, from account manager access | Low |
| Share of notified customers who leave | 0% | 10% | 30% | VP Customer Success's judgment | Low |
| Revenue per customer per year | $20,000 | $45,000 | $120,000 | Finance, FY2026 | High |
| Value of a lost customer | | 2 years of revenue | | Finance, from average remaining contract life | Medium |
| Contract claims per event | $10,000 (5th percentile) | | $250,000 (95th percentile), capped at $1,000,000 | General Counsel's view of liability caps in the standard contract | Medium |
| Cost of removing send and write | $5,000 | $15,000 | $40,000 | P. Raman's judgment of staff time lost. Not confirmed by sales or support | Low |
| Share that get through with send and write removed | 0.2% | 1% | 5% | P. Raman's judgment. Some roles keep send ability | Low |
| Cost of the control layer | $40,000 | $60,000 | $90,000 | Vendor list price plus half a day a week to run it. No quote | Medium |
| Share that get through with the control layer | 0.1% | 0.5% | 3% | P. Raman's judgment. Not tested | Low |

Lost renewals per event are calculated as customers affected × share who leave × revenue per customer × 2 years, applied only when customers are notified.

## Appendix: loss curve

The curve shows the chance of losing more than a given amount in a year, for each option.

![Loss exceedance curve for the three options](loss-curve.png)

| Annual loss above | Do nothing | Send and write removed | Control layer |
| --- | --- | --- | --- |
| $50,000 | 24% | 6% | 3% |
| $100,000 | 18% | 5% | 2% |
| $250,000 | 9% | 2% | 1% |
| $500,000 | 3% | Under 1% | Under 1% |

## Appendix: method and limits

The analysis follows a FAIR-based method: how often a loss event happens, multiplied by what it costs, with each estimate held as a range. A simulation of 100,000 possible years produced the figures, and a second run with a different random seed gave the same results to two significant figures. Figures are rounded.

FAIR is a trademark of the FAIR Institute. This analysis is not affiliated with or endorsed by the Institute and is not a certified FAIR analysis.

What the analysis could not see or does not cover:

- Injected content arriving by routes other than email.
- Logging complete enough to confirm that no event of this kind has already happened.
- Lost new business after an event. Nobody could estimate it, so the result leaves it out and is understated to that extent.
- Regulatory penalties. Counsel's view covers contract claims only.
- Other scenarios. This is one scenario, and the figures are not the company's total AI exposure.

The estimates belong to the people named in the inputs table. The model informs the decision and does not make it.

This report describes a live weakness and what it could cost. Share it only with the people making the decision.
