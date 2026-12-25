#!/usr/bin/env python3
# Copyright 2026 Workstreet
# SPDX-License-Identifier: Apache-2.0
"""FAIR-based Monte Carlo loss simulation.

Usage:
    python fair_sim.py input.json [--out results.json] [--chart curve.png]

Reads scenarios with three-point (min / likely / max) or 90% interval (p5 / p95)
estimates, simulates many possible years, and reports the range of annual loss,
the chance of at least one loss event, the size of a single event, and the effect
of each treatment option. See references/estimation.md for the input format.

Needs numpy. The chart needs matplotlib and is skipped if it is missing.
"""
import argparse
import json
import math
import sys

import numpy as np

PCTS = [10, 50, 90, 95, 99]


class InputError(ValueError):
    pass


def _check_three_point(d, what, lo=None, hi=None):
    for k in ("min", "likely", "max"):
        if k not in d:
            raise InputError(f"{what}: missing '{k}'")
    mn, ml, mx = float(d["min"]), float(d["likely"]), float(d["max"])
    if not (mn <= ml <= mx):
        raise InputError(f"{what}: need min <= likely <= max, got {mn}, {ml}, {mx}")
    if lo is not None and mn < lo:
        raise InputError(f"{what}: min {mn} is below {lo}")
    if hi is not None and mx > hi:
        raise InputError(f"{what}: max {mx} is above {hi}")
    return mn, ml, mx


def sample(d, n, rng, what, lo=0.0, hi=None):
    """Sample n values from an estimate.

    {"min","likely","max"}  -> PERT (a smoothed triangle weighted to 'likely')
    {"p5","p95"}            -> lognormal fitted to a 90% interval, optional "max" cap
    {"product": [a, b, ..]} -> the estimates multiplied together, each sampled on its own
    a bare number           -> that constant
    """
    if isinstance(d, (int, float)):
        return np.full(n, float(d))
    if "product" in d:
        out = np.ones(n)
        for i, part in enumerate(d["product"]):
            out = out * sample(part, n, rng, f"{what} / factor {i + 1}")
        return out
    if "p5" in d and "p95" in d:
        p5, p95 = float(d["p5"]), float(d["p95"])
        if not (0 < p5 <= p95):
            raise InputError(f"{what}: need 0 < p5 <= p95, got {p5}, {p95}")
        mu = (math.log(p5) + math.log(p95)) / 2
        sigma = (math.log(p95) - math.log(p5)) / (2 * 1.6448536)
        x = rng.lognormal(mu, sigma, n) if sigma > 0 else np.full(n, p5)
        if "max" in d:
            x = np.minimum(x, float(d["max"]))
        if hi is not None:
            x = np.minimum(x, hi)
        return x
    mn, ml, mx = _check_three_point(d, what, lo, hi)
    if mx == mn:
        return np.full(n, mn)
    lam = float(d.get("confidence", 4))
    a = 1 + lam * (ml - mn) / (mx - mn)
    b = 1 + lam * (mx - ml) / (mx - mn)
    return mn + rng.beta(a, b, n) * (mx - mn)


def loss_items(spec):
    if spec is None:
        return []
    return spec if isinstance(spec, list) else [spec]


def event_loss(items, n_events, rng, what, mask=None):
    total = np.zeros(n_events)
    by_form = {}
    for i, item in enumerate(items):
        form = item.get("form", f"loss {i + 1}") if isinstance(item, dict) else f"loss {i + 1}"
        x = sample(item, n_events, rng, f"{what} / {form}")
        if mask is not None:
            x = x * mask
        total += x
        by_form[form] = by_form.get(form, 0.0) + float(x.sum())
    return total, by_form


def simulate(sc, n, seed):
    """Return per-year annual loss, per-year event counts and per-event losses."""
    rng = np.random.default_rng(seed)
    name = sc.get("name", "scenario")
    if "frequency" in sc:
        lef = sample(sc["frequency"], n, rng, f"{name} / frequency")
    elif "threat_events" in sc and "susceptibility" in sc:
        tef = sample(sc["threat_events"], n, rng, f"{name} / threat_events")
        sus = sample(sc["susceptibility"], n, rng, f"{name} / susceptibility", 0.0, 1.0)
        lef = tef * sus
    else:
        raise InputError(f"{name}: give 'frequency', or both 'threat_events' and 'susceptibility'")
    if "frequency_multiplier" in sc:
        lef = lef * sample(sc["frequency_multiplier"], n, rng, f"{name} / frequency_multiplier")
    counts = rng.poisson(lef)
    n_events = int(counts.sum())
    year = np.repeat(np.arange(n), counts)

    primary = loss_items(sc.get("primary_loss"))
    if not primary:
        raise InputError(f"{name}: 'primary_loss' is required")
    loss, forms = event_loss(primary, n_events, rng, f"{name} / primary_loss")

    sec = sc.get("secondary")
    if sec:
        p = sample(sec.get("probability", 1.0), n_events, rng, f"{name} / secondary probability", 0.0, 1.0)
        happens = rng.random(n_events) < p
        sloss, sforms = event_loss(loss_items(sec.get("loss")), n_events, rng,
                                   f"{name} / secondary loss", mask=happens)
        loss = loss + sloss
        for k, v in sforms.items():
            forms["secondary: " + k] = forms.get("secondary: " + k, 0.0) + v
    if "loss_multiplier" in sc:
        m = sample(sc["loss_multiplier"], n_events, rng, f"{name} / loss_multiplier")
        loss = loss * m
        forms = {k: v * float(m.mean()) for k, v in forms.items()}

    annual = np.bincount(year, weights=loss, minlength=n) if n_events else np.zeros(n)
    return annual, counts, loss, forms


def pct(x, ps=PCTS):
    if len(x) == 0:
        return {f"p{p}": 0.0 for p in ps}
    return {f"p{p}": float(v) for p, v in zip(ps, np.percentile(x, ps))}


def band(value, bands):
    for b in bands:
        if "up_to" not in b or value <= float(b["up_to"]):
            return b["label"]
    return bands[-1]["label"]


def summarize(annual, counts, loss, forms, n):
    total = sum(forms.values()) or 1.0
    return {
        "chance_of_any_loss_in_a_year": float((counts > 0).mean()),
        "events_per_year_mean": float(counts.mean()),
        "annual_loss_mean": float(annual.mean()),
        "annual_loss": pct(annual),
        "single_event_loss": pct(loss),
        "share_of_loss_by_form": {k: round(v / total, 3) for k, v in sorted(forms.items(), key=lambda kv: -kv[1])},
    }


def exceedance(annual, points=40):
    pos = annual[annual > 0]
    if len(pos) == 0:
        return []
    lo, hi = np.percentile(pos, [1, 99.9])
    if hi <= lo:
        return [{"loss": float(hi), "chance_of_exceeding": float((annual > hi).mean())}]
    xs = np.logspace(math.log10(max(lo, 1.0)), math.log10(hi), points)
    return [{"loss": float(x), "chance_of_exceeding": float((annual > x).mean())} for x in xs]


def _bounds(d):
    """Low and high end of an estimate, or None if it is fixed."""
    if isinstance(d, dict):
        if "p5" in d and "p95" in d:
            lo, hi = float(d["p5"]), float(d["p95"])
        elif "min" in d and "max" in d:
            lo, hi = float(d["min"]), float(d["max"])
        else:
            return None
        return (lo, hi) if hi > lo else None
    return None


def _uncertain_inputs(sc):
    """Yield (label, path) for every input that is a range."""
    for key, label in (("frequency", "how often"), ("threat_events", "attempts per year"),
                       ("susceptibility", "share of attempts that get through")):
        if _bounds(sc.get(key)):
            yield label, (key,)

    def items(spec, base, prefix):
        seq = spec if isinstance(spec, list) else [spec]
        for i, item in enumerate(seq):
            path = base + ((i,) if isinstance(spec, list) else ())
            if not isinstance(item, dict):
                continue
            form = prefix + item.get("form", f"loss {i + 1}")
            if "product" in item:
                for j, part in enumerate(item["product"]):
                    if _bounds(part):
                        name = part.get("name", f"part {j + 1}")
                        yield f"{form}: {name}", path + ("product", j)
            elif _bounds(item):
                yield form, path

    if sc.get("primary_loss") is not None:
        yield from items(sc["primary_loss"], ("primary_loss",), "")
    sec = sc.get("secondary")
    if sec:
        if _bounds(sec.get("probability")):
            yield "chance of follow-on loss", ("secondary", "probability")
        if sec.get("loss") is not None:
            yield from items(sec["loss"], ("secondary", "loss"), "secondary: ")


def _get(obj, path):
    for k in path:
        obj = obj[k]
    return obj


def _fixed(sc, path, value):
    import copy
    out = copy.deepcopy(sc)
    parent = _get(out, path[:-1])
    old = parent[path[-1]]
    if len(path) >= 2 and path[-2] == "product":
        parent[path[-1]] = value
    elif isinstance(old, dict) and "form" in old:
        parent[path[-1]] = {"form": old["form"], "min": value, "likely": value, "max": value}
    else:
        parent[path[-1]] = value
    return out


def sensitivity(sc, seed, n=20000):
    """Hold each ranged input at its low end, then its high end, and see how far the
    average annual loss moves. The widest swing is the input the answer rests on most."""
    rows = []
    for label, path in _uncertain_inputs(sc):
        lo, hi = _bounds(_get(sc, path))
        a_lo = float(simulate(_fixed(sc, path, lo), n, seed)[0].mean())
        a_hi = float(simulate(_fixed(sc, path, hi), n, seed)[0].mean())
        rows.append({"input": label, "low_value": lo, "high_value": hi,
                     "annual_loss_mean_at_low": a_lo, "annual_loss_mean_at_high": a_hi,
                     "swing": abs(a_hi - a_lo)})
    rows.sort(key=lambda r: -r["swing"])
    return rows


def apply_treatment(sc, t):
    out = dict(sc)
    for k in ("frequency", "threat_events", "susceptibility", "primary_loss", "secondary",
              "frequency_multiplier", "loss_multiplier"):
        if k in t:
            out[k] = t[k]
    if "frequency" in t:
        out.pop("threat_events", None)
        out.pop("susceptibility", None)
    return out


def run(cfg):
    n = int(cfg.get("iterations", 50000))
    seed = int(cfg.get("seed", 1))
    scale = cfg.get("scale") or {}
    results = {"currency": cfg.get("currency", "USD"), "iterations": n, "seed": seed, "scenarios": []}
    curves = []
    portfolio = np.zeros(n)
    scenarios = cfg.get("scenarios") or []
    if not scenarios:
        raise InputError("no scenarios given")
    for i, sc in enumerate(scenarios):
        s_seed = seed + 1000 * i
        annual, counts, loss, forms = simulate(sc, n, s_seed)
        portfolio += annual
        r = {"name": sc.get("name", f"scenario {i + 1}")}
        r.update(summarize(annual, counts, loss, forms, n))
        r["sensitivity"] = sensitivity(sc, s_seed)
        r["loss_exceedance"] = exceedance(annual)
        if scale:
            mapped = {}
            if scale.get("likelihood"):
                mapped["likelihood"] = band(r["chance_of_any_loss_in_a_year"], scale["likelihood"])
            if scale.get("impact"):
                mapped["impact_typical_event"] = band(r["single_event_loss"]["p50"], scale["impact"])
                mapped["impact_bad_event_p90"] = band(r["single_event_loss"]["p90"], scale["impact"])
            r["on_company_scale"] = mapped
        curves.append((r["name"], annual))
        treatments = []
        for t in sc.get("treatments") or []:
            # Same seed as the baseline, so the comparison reflects the treatment and not luck.
            ta, tc, tl, tf = simulate(apply_treatment(sc, t), n, s_seed)
            ts = summarize(ta, tc, tl, tf, n)
            cspec = t.get("annual_cost", 0) or 0
            # Cost can be a fixed number or a range. A range is sampled per simulated year.
            costs = sample(cspec, n, np.random.default_rng(s_seed + 500), f"{r['name']} / annual_cost")
            cost = float(costs.mean())
            if isinstance(cspec, dict) and "min" in cspec and "max" in cspec:
                c_lo, c_hi = float(cspec["min"]), float(cspec["max"])
            else:
                c_lo, c_hi = (float(v) for v in np.percentile(costs, [5, 95]))
            reduction = r["annual_loss_mean"] - ts["annual_loss_mean"]
            entry = {
                "name": t.get("name", "treatment"),
                "annual_cost": cost,
                "annual_cost_low": c_lo,
                "annual_cost_high": c_hi,
                "chance_of_any_loss_in_a_year": ts["chance_of_any_loss_in_a_year"],
                "annual_loss_mean": ts["annual_loss_mean"],
                "annual_loss": ts["annual_loss"],
                "single_event_loss": ts["single_event_loss"],
                "reduction_in_mean_annual_loss": reduction,
                "reduction_in_p90_annual_loss": r["annual_loss"]["p90"] - ts["annual_loss"]["p90"],
                "net_benefit_per_year": reduction - cost,
                "net_benefit_at_low_cost": reduction - c_lo,
                "net_benefit_at_high_cost": reduction - c_hi,
                "break_even_annual_cost": reduction,
                "chance_treatment_beats_its_cost": float(((annual - ta) > costs).mean()),
            }
            treatments.append(entry)
            curves.append((f"  with: {entry['name']}", ta))
        if treatments:
            r["treatments"] = treatments
        results["scenarios"].append(r)
    if len(scenarios) > 1:
        results["all_scenarios_combined"] = {
            "note": "Adds the scenarios as if they were independent. Shared causes would make bad years worse than this shows.",
            "annual_loss_mean": float(portfolio.mean()),
            "annual_loss": pct(portfolio),
        }
    return results, curves


def chart(curves, path, currency):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return "matplotlib not installed, chart skipped"
    import textwrap
    from matplotlib.ticker import FuncFormatter

    def money(v, _pos=None):
        for size, unit in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
            if v >= size:
                return f"{v / size:g}{unit}"
        return f"{v:g}"

    fig, ax = plt.subplots(figsize=(8, 5.2), dpi=150)
    drew = False
    for name, annual in curves:
        pts = exceedance(annual, 80)
        if len(pts) < 2:
            continue
        ax.plot([p["loss"] for p in pts], [100 * p["chance_of_exceeding"] for p in pts], label=textwrap.shorten(name, 70, placeholder="..."), linewidth=2)
        drew = True
    if not drew:
        plt.close(fig)
        return "no losses simulated, chart skipped"
    ax.set_xscale("log")
    ax.set_xlabel(f"Annual loss ({currency})")
    ax.set_ylabel("Chance of losing more than this in a year (%)")
    ax.set_title("Loss exceedance")
    ax.grid(True, which="both", alpha=0.25)
    ax.xaxis.set_major_formatter(FuncFormatter(money))
    ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=1, frameon=False)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--out")
    ap.add_argument("--chart")
    a = ap.parse_args()
    try:
        with open(a.input) as f:
            cfg = json.load(f)
        results, curves = run(cfg)
    except (InputError, json.JSONDecodeError, OSError) as e:
        print(f"Input problem: {e}", file=sys.stderr)
        sys.exit(2)
    if a.chart:
        results["chart"] = chart(curves, a.chart, results["currency"])
    text = json.dumps(results, indent=2)
    if a.out:
        with open(a.out, "w") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
