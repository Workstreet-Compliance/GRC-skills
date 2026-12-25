# Cyber risk quantifier

A skill for Claude that sizes a cyber or AI risk so someone can make a decision about it. It uses a FAIR-based method: how often a loss event happens, and how much it costs when it does, each held as a range.

Written and maintained by [Workstreet](https://www.workstreet.com).

## What it does

Most risk ratings are a colour chosen in a meeting. That works for sorting a long list. It does not help you decide whether a control is worth $80,000 a year, whether a finding can wait until next quarter, or which three risks belong in front of the board.

This skill walks through the analysis with you:

1. **Starts with the decision.** What is being decided, and by whom.
2. **Scopes the scenario.** Turns a topic such as "ransomware" or "AI risk" into a specific event: an asset, a threat, a route and an effect.
3. **Picks the depth.** A rating on your own scale, a rough range, or a full simulation. It goes deeper only when the extra work could change the decision.
4. **Builds the estimates with you.** Low, most likely and high for each input, from your own data first. It pushes back once on answers that look too narrow or do not fit the scenario.
5. **Runs the numbers.** A simulation of many possible years, with the result mapped back to your company's risk scale.
6. **Compares options.** What each treatment costs, what it saves, and the most it could cost and still pay for itself. Doing nothing is always one of the options.
7. **Writes the report.** One page for the person deciding, with the working in an appendix.

It also tells you which inputs the answer rests on, and says so plainly when the estimates are too uncertain to settle the decision.

## Who it is for

Security and risk leaders, and the people doing that job without the title: a CTO, a GRC lead, a fractional security lead, a risk analyst. You do not need to know FAIR terms. The skill uses plain words.

## What you get

See the [sample report](assets/sample-report/sample-report.md). It is a complete output for a fictional company, with the [inputs](assets/sample-report/input.json) that produced it. The company and every figure in it are invented.

## Things you can ask

- "Our CFO wants a number for ransomware."
- "Is this control worth $80k a year?"
- "How bad would it be if this vendor got breached?"
- "Which of these five risks matters most?"
- "What's our exposure if the support agent leaks customer data?"
- "Can we accept this pen test finding until Q3?"

## Install

**Claude (web, desktop, mobile)**

1. Download this folder as a ZIP file.
2. In Claude, go to where you manage skills and upload the ZIP. On most accounts this is Customize > Skills. Anthropic's guide has the current steps: [Use skills in Claude](https://support.claude.com/en/articles/12512180).
3. Code execution needs to be turned on for your account. The simulation depends on it.

**Claude Code**

Copy this folder into your skills directory, for example `~/.claude/skills/cyber-risk-quantifier/`.

Once it is installed you do not need to call it by name. Describe the risk or the decision and Claude will use the skill when it fits.

## Requirements

- Python 3 with `numpy` for the simulation.
- `matplotlib` for the loss curve chart. The script skips the chart if it is missing.
- If code cannot run in your session, the skill falls back to a rating or a rough range and tells you so.

If a compliance or risk platform is connected to Claude, the skill reads your risk scale and register from it. If not, it asks you for them.

## What is in the folder

| Path | What it is |
| --- | --- |
| `SKILL.md` | The instructions Claude follows |
| `scripts/fair_sim.py` | The loss simulation |
| `references/estimation.md` | How to build honest estimates, and the input format |
| `references/scenario-library.md` | Starting points for common cyber scenarios |
| `references/ai-scenarios.md` | Scenarios for AI use, AI products and agents |
| `assets/example-input.json` | A small example of the input format |
| `assets/sample-report/` | A full sample report, its inputs and its chart |
| `LICENSE`, `NOTICE` | The Apache 2.0 license and the attribution notice |

## Running the simulation on its own

The script works without Claude if you want to check a result or build on it.

```bash
python scripts/fair_sim.py assets/sample-report/input.json --out results.json --chart loss-curve.png
```

The input format is described in `references/estimation.md`.

## What it will not do

- **Invent numbers.** It does not quote breach costs or industry averages from memory. Outside figures are looked up and cited each time, or left out.
- **Give a single figure.** Results are ranges with the chance attached.
- **Tune inputs to reach a result.** If you want to see how the answer moves under different assumptions, it will show you, labelled as such.
- **Make the decision.** It informs the person who owns the risk.

## Method and limits

The method follows the FAIR model, which is published as an open standard by The Open Group. FAIR is a trademark of the FAIR Institute. This skill is not affiliated with or endorsed by either organisation, and its output is not a certified FAIR analysis. For AI risk it draws on the FAIR Institute's FAIR-AIR approach and the NIST AI Risk Management Framework.

A model like this does not predict. It does not cover events nobody thought to scope, and it adds scenarios together as if they were independent. The results are only as good as the estimates that go in, which is why the report lists every input with its source.

This is practical guidance. It is not legal, financial, insurance or audit advice, and it does not replace an actuary, a broker, counsel or an auditor.

A finished report lists live weaknesses and what they would cost. Treat it as sensitive.

## Help from Workstreet

Workstreet runs FAIR-based risk analysis as part of its security and GRC services. If you want an independent review of an analysis before it goes to a board or an insurer, or someone to run the work with you, [book a call](https://www.workstreet.com/scheduler?cta=skill-cyber-risk-quantifier&utm_source=github&utm_medium=referral&utm_campaign=cyber-risk-quantifier).

## License

Licensed under the [Apache License, Version 2.0](LICENSE). You can use, change and share this skill, including at work and in commercial settings, as long as you keep the license and the [NOTICE](NOTICE) file with it and say what you changed.

The license does not cover the Workstreet name or logo. If you publish a changed version, give it your own name and do not present it as Workstreet's.

## Feedback

Open an issue for a bug, a scenario you would like added, or a result that looks wrong. Do not include real company data in an issue.

## Version

0.5, December 2026.

More about this skill: https://www.workstreet.com/ai-skills/cyber-risk-quantifier
