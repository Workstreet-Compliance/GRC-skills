# Estimation guide

Read this before building estimates or writing simulation input.

Contents: getting honest ranges, where figures come from, how the model fits together, simulation input format, reading the results, mapping to a company scale.

## Getting honest ranges from people

People asked for a range give one that is too narrow. These steps widen it to something they would bet on.

1. **Ask for the extremes first.** "What is the least this could cost? What is the most, short of the company failing?" Asking for the likely value first anchors everything around it.
2. **Aim for a 90% range.** They should be surprised one time in ten if the truth fell outside it.
3. **Test it with a bet.** "Would you rather win $1,000 if the true figure is inside your range, or win $1,000 on a spin that pays out nine times in ten?" If they prefer the spin, the range is too narrow. Widen it until they do not care which.
4. **Test each end.** "What would have to be true for it to be above your maximum?" If they can describe that easily, the maximum is too low.
5. **Break it down when they are stuck.** Nobody knows the cost of an outage. Most people know roughly how long it would last, what an hour of lost sales is worth, and how many people would be pulled in to fix it.
6. **Use reference points.** "Has this happened here? At a company you know? More than once a year or less than once in ten?" Frequency is easier to bracket than to state.
7. **Then ask for the most likely value** inside the range.

### When you ask by offering bands

On a phone or in a quick exchange it is easier for people to tap a band than to type three numbers. That works, with three cautions.

- Ask them to pick every band they find plausible, and use the bottom of the lowest and the top of the highest as the range.
- If they pick a single band, do not accept it yet. Ask once: "What would have to happen for it to land in the band above, or the band below?" People who can answer that easily should widen the range. If they still hold to one band, use it and record that the range is narrow by their choice.
- A band gives you no most likely value. Ask for it on every input, not only the first. The most likely value moves the result as much as the ends of the range do, and a midpoint is rarely what the person believes. If you cannot, use the p5 and p95 form, which needs none, or use the midpoint and write beside the input that the midpoint is your assumption and not theirs. Never fill it in silently.

Make the top band open-ended only if you follow up on it. "Over $300K" is not an input until they say how far over.

### Sense-check against the scenario

Compare each answer with what the scenario implies and say so when they do not fit. A response cost at the bottom of the scale does not sit easily with notifying dozens of customers and involving counsel. Raise the mismatch once, plainly, and let them decide. Their answer stands, and the mismatch goes in the list of inputs to challenge.

### Building a customer-loss estimate

Lost customers are often the largest part of the loss, so build the figure from parts they can each estimate, and multiply the parts with the `product` form described below.

- How many customers are affected in one event.
- What share of those leave or do not renew.
- What one customer is worth. Ask how many years of revenue a lost customer represents. If they do not say, use one year and mark it as your assumption, because it is usually too low.

Lost new business is separate: deals that stall or are lost because of the event, and referrals from partners that slow down. Ask about it. If they cannot estimate it, leave it out and say in the output that the result does not include it.

Record who gave each estimate. If two people disagree, keep the wider range and note the disagreement. It often points at the input worth researching.

## Where figures come from

In order of preference:

1. **The company's own records.** Incident history, outage logs, finance figures, contracts with penalty clauses, insurance policy terms, staff cost rates.
2. **Named outside sources, looked up now.** Annual breach and incident reports, insurance claims studies, regulator enforcement records and published penalties, a vendor's own incident history. Search for the current edition every time. Record the name, the year and the specific figure used. Check that the population fits: a figure drawn mostly from large enterprises does not transfer to a 60-person software company without adjustment, and you should say what adjustment you made and why.
3. **Calibrated judgment** from the people closest to the system, using the steps above.

Never state an outside figure from memory. These reports change every year, and a remembered number with no source is the fastest way to lose the reader's trust in the whole analysis.

For fines, the statutory maximum is almost never the right maximum. Look at what regulators have imposed on comparable organisations for comparable events, and ask counsel.

## How the model fits together

In plain terms, with the FAIR term in brackets for people who use them.

- **Annual loss** = how often × how much.
- **How often** (loss event frequency) can be estimated directly, or as:
  - **Attempts per year** (threat event frequency): how often the threat makes a real attempt. This itself comes from how often the threat comes into contact with the asset and how likely it is to act.
  - **Share that get through** (vulnerability, or susceptibility): the chance an attempt becomes a loss, given the threat's capability against the controls in place.
- **How much** (loss magnitude) is:
  - **Direct loss** (primary): what the company bears from the event itself. Usually response, productivity and replacement.
  - **Follow-on loss** (secondary): what comes from outsiders reacting. Usually fines and judgments, reputation, and sometimes competitive advantage. It has its own chance of happening and its own size.

Estimate at the highest level you have good information for. If they have ten years of incident history, estimate frequency directly. Split it into attempts and share-through only when that is where their knowledge is, or when a treatment changes one and not the other.

Controls act in one of three places, and placing each treatment tells you which input to change: making attempts fail (share that get through), limiting damage (loss per event), or reducing outside reaction (chance or size of follow-on loss).

## Simulation input format

`scripts/fair_sim.py` reads one JSON file.

```json
{
  "currency": "USD",
  "iterations": 50000,
  "seed": 1,
  "scale": {
    "likelihood": [
      {"label": "Rare", "up_to": 0.05},
      {"label": "Possible", "up_to": 0.5},
      {"label": "Likely"}
    ],
    "impact": [
      {"label": "Low", "up_to": 50000},
      {"label": "High", "up_to": 2000000},
      {"label": "Critical"}
    ]
  },
  "scenarios": [
    {
      "name": "One-sentence scenario",
      "frequency": {"min": 0.05, "likely": 0.2, "max": 1},
      "primary_loss": [
        {"form": "response", "min": 0, "likely": 0, "max": 0},
        {"form": "productivity", "min": 0, "likely": 0, "max": 0}
      ],
      "secondary": {
        "probability": {"min": 0.1, "likely": 0.3, "max": 0.6},
        "loss": [
          {"form": "fines and judgments", "p5": 1, "p95": 1},
          {"form": "reputation", "min": 0, "likely": 0, "max": 0}
        ]
      },
      "treatments": [
        {"name": "Option A", "annual_cost": 0, "frequency": {"min": 0.01, "likely": 0.05, "max": 0.3}}
      ]
    }
  ]
}
```

The zeros and ones above are blanks to fill in, not values.

**Ways to give an estimate**

- `{"min", "likely", "max"}`: three-point estimate. Use this by default.
- `{"p5", "p95"}`: a 90% range with a long upper tail. Use it for losses that are usually modest and occasionally very large, such as fines or legal costs. Add `"max"` to cap it.
- A bare number: a fixed value.
- `{"product": [estimate, estimate, ...]}`: several estimates multiplied together, for a loss built from parts, such as clients affected × share who leave × revenue per client. Give each part a `"name"`, such as `{"name": "share who leave", "min": 0, "likely": 0.05, "max": 0.3}`, so the sensitivity output can name it. Use this instead of multiplying the minimums, likely values and maximums by hand. Hand multiplication stretches the range and overstates the average, because it assumes every part hits its extreme at once.

**Frequency.** Give `frequency` in loss events per year, or give both `threat_events` (attempts per year) and `susceptibility` (share that get through, 0 to 1).

**Loss.** `primary_loss` is one estimate or a list, each with a `form` label. Amounts are per event. `secondary` is optional and has a `probability` (0 to 1) and a `loss` list.

**Scale.** Optional. `likelihood` bands are the chance of at least one event in a year. `impact` bands are the loss from a single event. List bands from lowest to highest and leave `up_to` off the top one. If their scale defines likelihood another way, such as "once in N years", convert it and show the conversion.

**Treatments.** Each has a `name`, an `annual_cost` (a number, or a range in any of the forms above, which is usually more honest for a control nobody has priced yet), and whichever inputs it changes: `frequency`, `threat_events`, `susceptibility`, `primary_loss` or `secondary`. Anything not listed stays as in the baseline. If it is easier to estimate a treatment as a proportion, use `frequency_multiplier` or `loss_multiplier`, for example `{"min": 0.2, "likely": 0.4, "max": 0.8}` for "cuts it to between 20% and 80% of today".

Several scenarios can go in one file. The script also reports them combined, treating them as independent.

## Reading the results

- `chance_of_any_loss_in_a_year`: say it as "about one in N".
- `annual_loss_mean`: the expected annual loss. Useful for comparing options. It is an average over many imagined years and is not what any single year looks like.
- `annual_loss` percentiles: for a rare event, p50 is often zero, meaning that in most years nothing happens. Say that in words. p90 and p95 are the bad years.
- `single_event_loss`: what one event costs. p50 is the typical event, p90 a bad one. This is usually the most intuitive figure for an executive.
- `share_of_loss_by_form`: which kind of loss drives the total. Test the biggest one hardest.
- `sensitivity`: each ranged input held at its low end and then its high end, with the average annual loss at each, sorted by how far the result swings. The top two or three rows are what the answer rests on. Name them in the report, with their source, and say what evidence would narrow each. If the swing on one input is wider than the gap between the options being compared, the analysis cannot settle the decision until that input is better known, and the honest recommendation is to go and find out.
- `on_company_scale`: likelihood and impact in their labels. Report both the typical and the bad event if they land in different bands.
- Treatments: `reduction_in_mean_annual_loss` and `net_benefit_per_year` for the average case, `net_benefit_at_low_cost` and `net_benefit_at_high_cost` when the cost was a range, `break_even_annual_cost` for the most the treatment could cost and still pay for itself on average, `reduction_in_p90_annual_loss` for the bad year, and `chance_treatment_beats_its_cost` for how often the saving in a year exceeds the cost. A control against a rare, severe event will show a low figure there and can still be worth buying, in the same way insurance is. Explain that when it comes up.

Run it twice with different seeds if a figure sits close to a threshold. If the conclusion flips, the analysis cannot separate the two and you should say so.

## Mapping to a scale without money bands

Many scales define impact in words: "significant customer impact", "regulatory attention". Do not invent money thresholds for them. Give the result in money and in the words of the event, place it on their scale using their definitions, and suggest they agree money bands so future analyses line up.
