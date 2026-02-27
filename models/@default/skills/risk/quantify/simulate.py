#!/usr/bin/env python3
"""simulate.py: Monte Carlo simulation of annual loss for a list of risks.

Part of the risk manager's `quantify` skill. One Python 3 file, standard library only.
The method is the one `references/monte-carlo.md` describes; change both together.

Usage:
    python3 -I simulate.py <risks.csv|risks.json|->   [--seed N] [--trials N] [--thresholds a,b,...]
    python3 -I simulate.py --selftest

Input, one row or object per risk (`references/simulate-input.md`):
    id            required, unique
    title         optional
    freq_min      required, events per period (a year unless the inputs say otherwise)
    freq_likely   required
    freq_max      required
    loss_min      required, loss per event, in the unit of the inputs
    loss_likely   required
    loss_max      required
    loss_shape    optional, "pert" (default) or "lognormal"
    source        required, the cited dataset or the named estimator behind the ranges

Method, per trial and per risk:
    rate   = PERT(freq_min, freq_likely, freq_max)
    events = Poisson(rate)
    loss   = sum of `events` draws of PERT(loss_min, loss_likely, loss_max), or of a lognormal
             whose 5th and 95th percentiles are loss_min and loss_max
The aggregate is the sum of the risks' losses in the same trial, so the risks are treated as
independent. Percentiles use the nearest-rank definition.

Exit status: 0 on success, 1 when the input is refused, 2 on bad usage or a failed self-test.
"""

import argparse
import csv
import io
import json
import math
import pathlib
import random
import sys

DEFAULT_SEED = 20260227
DEFAULT_TRIALS = 10_000
PERCENTILES = (50, 90, 95)
Z95 = 1.6448536269514722  # standard normal quantile at 0.95; the 90 per cent range spans +/- Z95
POISSON_CHUNK = 30.0  # rates above this are drawn as a sum of Poisson draws of at most this rate
FIELDS = ("freq_min", "freq_likely", "freq_max", "loss_min", "loss_likely", "loss_max")
SHAPES = ("pert", "lognormal")


class InputError(Exception):
    """An input the script refuses; the message names the row."""


# --- distributions ------------------------------------------------------------------------


def pert_params(low, likely, high):
    """Beta shape parameters of the PERT distribution with the usual weight of 4."""
    span = high - low
    alpha = 1.0 + 4.0 * (likely - low) / span
    beta = 1.0 + 4.0 * (high - likely) / span
    return alpha, beta


def pert_mean(low, likely, high):
    return (low + 4.0 * likely + high) / 6.0


def draw_pert(rng, low, likely, high):
    if high == low:
        return low
    alpha, beta = pert_params(low, likely, high)
    return low + (high - low) * rng.betavariate(alpha, beta)


def lognormal_params(p05, p95):
    """mu and sigma of the lognormal whose 5th and 95th percentiles are p05 and p95."""
    mu = (math.log(p05) + math.log(p95)) / 2.0
    sigma = (math.log(p95) - math.log(p05)) / (2.0 * Z95)
    return mu, sigma


def draw_lognormal(rng, p05, p95):
    if p95 == p05:
        return p05
    mu, sigma = lognormal_params(p05, p95)
    return rng.lognormvariate(mu, sigma)


def draw_poisson(rng, rate):
    """Poisson draw by Knuth's multiplication method, split into chunks so exp() never underflows."""
    count = 0
    while rate > 0.0:
        chunk = min(rate, POISSON_CHUNK)
        rate -= chunk
        limit = math.exp(-chunk)
        product = rng.random()
        while product > limit:
            count += 1
            product *= rng.random()
    return count


def nearest_rank(sorted_values, percent):
    """Smallest value with at least `percent` per cent of the values at or below it."""
    n = len(sorted_values)
    rank = max(1, math.ceil(percent / 100.0 * n))
    return sorted_values[rank - 1]


# --- input --------------------------------------------------------------------------------


def parse_rows(text, name):
    """Rows from CSV or JSON text; JSON is a list of objects or {"risks": [...]}."""
    stripped = text.lstrip()
    if stripped.startswith("[") or stripped.startswith("{"):
        try:
            data = json.loads(text)
        except json.JSONDecodeError as err:
            raise InputError(f"{name}: not valid JSON ({err.msg} at line {err.lineno})")
        if isinstance(data, dict):
            data = data.get("risks")
        if not isinstance(data, list) or not all(isinstance(r, dict) for r in data):
            raise InputError(f"{name}: JSON must be a list of risk objects or {{\"risks\": [...]}}")
        return [{str(k): ("" if v is None else str(v)) for k, v in r.items()} for r in data]
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames is None:
        raise InputError(f"{name}: empty input")
    return [{(k or "").strip(): (v or "").strip() for k, v in r.items()} for r in reader]


def validate(rows):
    if not rows:
        raise InputError("no risks in the input")
    risks, seen = [], set()
    for n, row in enumerate(rows, 1):
        rid = row.get("id", "").strip()
        where = f"row {n}" + (f" ({rid})" if rid else "")
        if not rid:
            raise InputError(f"{where}: no id")
        if rid in seen:
            raise InputError(f"{where}: id {rid} appears twice")
        seen.add(rid)
        source = row.get("source", "").strip()
        if not source:
            raise InputError(
                f"{where}: no source. Every range needs a cited dataset or a named estimator; "
                "the script never runs on a range with no source"
            )
        values = {}
        for field in FIELDS:
            raw = row.get(field, "").strip()
            if not raw:
                raise InputError(f"{where}: {field} is missing")
            try:
                value = float(raw)
            except ValueError:
                raise InputError(f"{where}: {field} is not a number ({raw!r})")
            if not math.isfinite(value) or value < 0:
                raise InputError(f"{where}: {field} must be a finite number of zero or more")
            values[field] = value
        for kind in ("freq", "loss"):
            low, likely, high = (values[f"{kind}_{p}"] for p in ("min", "likely", "max"))
            if not low <= likely <= high:
                raise InputError(f"{where}: {kind}_min <= {kind}_likely <= {kind}_max does not hold")
        shape = (row.get("loss_shape", "").strip() or "pert").lower()
        if shape not in SHAPES:
            raise InputError(f"{where}: loss_shape must be pert or lognormal, not {shape!r}")
        if shape == "lognormal" and values["loss_min"] <= 0:
            raise InputError(f"{where}: a lognormal loss needs loss_min above zero")
        risks.append(
            {"id": rid, "title": row.get("title", "").strip(), "shape": shape, "source": source, **values}
        )
    return risks


# --- simulation ---------------------------------------------------------------------------


def simulate(risks, trials, seed):
    """Annual loss per trial for each risk and in aggregate, from one seeded generator."""
    rng = random.Random(seed)
    per_risk = {r["id"]: [0.0] * trials for r in risks}
    aggregate = [0.0] * trials
    for t in range(trials):
        total = 0.0
        for r in risks:
            rate = draw_pert(rng, r["freq_min"], r["freq_likely"], r["freq_max"])
            events = draw_poisson(rng, rate)
            loss = 0.0
            for _ in range(events):
                if r["shape"] == "lognormal":
                    loss += draw_lognormal(rng, r["loss_min"], r["loss_max"])
                else:
                    loss += draw_pert(rng, r["loss_min"], r["loss_likely"], r["loss_max"])
            per_risk[r["id"]][t] = loss
            total += loss
        aggregate[t] = total
    return per_risk, aggregate


def default_thresholds(sorted_aggregate):
    """The 1, 2, 5 series of powers of ten from the aggregate P10 up to the largest trial."""
    low = nearest_rank(sorted_aggregate, 10)
    high = sorted_aggregate[-1]
    if high <= 0:
        return [0.0]
    start = max(low, high / 1e6, 1e-9)
    exponent = math.floor(math.log10(start))
    out = []
    while True:
        for step in (1, 2, 5):
            value = step * 10.0 ** exponent
            if value < start:
                continue
            if value > high:
                return out or [high]
            out.append(value)
        exponent += 1


def fmt(value):
    if value == 0:
        return "0"
    if abs(value) >= 100:
        return f"{value:,.0f}"
    return f"{value:,.4g}"


def report(risks, per_risk, aggregate, trials, seed, thresholds):
    lines = []
    out = lines.append
    out("# Simulated loss per period")
    out("")
    out(f"Method: Monte Carlo, {trials:,} trials, seed {seed}. Event count per period is Poisson with a "
        "PERT-distributed rate; loss per event is PERT, or lognormal fitted to a 90 per cent range. "
        "Risks are treated as independent. Percentiles are nearest-rank. Amounts are in the unit of the inputs.")
    out("These figures restate the ranges below; they are only as good as those ranges and are no forecast.")
    out("")
    out("## Inputs")
    out("")
    out("| id | title | events per period (min / likely / max) | loss per event (min / likely / max) | loss shape | source |")
    out("|---|---|---|---|---|---|")
    for r in risks:
        freq = " / ".join(fmt(r[f"freq_{p}"]) for p in ("min", "likely", "max"))
        loss = " / ".join(fmt(r[f"loss_{p}"]) for p in ("min", "likely", "max"))
        shape = r["shape"] + (" (5th and 95th percentiles; likely not used)" if r["shape"] == "lognormal" else "")
        out(f"| {r['id']} | {r['title']} | {freq} | {loss} | {shape} | {r['source']} |")
    out("")
    out("## Percentiles of loss per period")
    out("")
    out("| id | mean | P50 | P90 | P95 | periods with a loss |")
    out("|---|---|---|---|---|---|")
    rows = [(r["id"], per_risk[r["id"]]) for r in risks] + [("aggregate", aggregate)]
    for rid, values in rows:
        ordered = sorted(values)
        mean = math.fsum(values) / trials
        hit = sum(1 for v in values if v > 0) / trials
        cells = " | ".join(fmt(nearest_rank(ordered, p)) for p in PERCENTILES)
        out(f"| {rid} | {fmt(mean)} | {cells} | {hit:.1%} |")
    out("")
    out("## Loss exceedance (aggregate)")
    out("")
    out("| loss per period above | probability |")
    out("|---|---|")
    for threshold in thresholds:
        share = sum(1 for v in aggregate if v > threshold) / trials
        out(f"| {fmt(threshold)} | {share:.1%} |")
    return "\n".join(lines) + "\n"


def run(text, name, trials, seed, thresholds):
    risks = validate(parse_rows(text, name))
    per_risk, aggregate = simulate(risks, trials, seed)
    if thresholds is None:
        thresholds = default_thresholds(sorted(aggregate))
    return report(risks, per_risk, aggregate, trials, seed, thresholds)


# --- self-test ----------------------------------------------------------------------------


def selftest():
    failures = []

    def check(name, ok, detail=""):
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f": {detail}" if detail and not ok else ""))
        if not ok:
            failures.append(name)

    rng = random.Random(1)
    draws = [draw_pert(rng, 10.0, 20.0, 60.0) for _ in range(200_000)]
    mean, expected = sum(draws) / len(draws), pert_mean(10.0, 20.0, 60.0)
    check("PERT mean matches (min + 4 x likely + max) / 6", abs(mean - expected) / expected < 0.01,
          f"{mean:.3f} against {expected:.3f}")
    check("PERT draws stay inside the range", min(draws) >= 10.0 and max(draws) <= 60.0)

    rng = random.Random(2)
    draws = sorted(draw_lognormal(rng, 1_000.0, 100_000.0) for _ in range(200_000))
    p05, p95 = nearest_rank(draws, 5), nearest_rank(draws, 95)
    check("lognormal 5th percentile is loss_min", abs(p05 - 1_000.0) / 1_000.0 < 0.03, f"{p05:.1f}")
    check("lognormal 95th percentile is loss_max", abs(p95 - 100_000.0) / 100_000.0 < 0.03, f"{p95:.1f}")

    for rate in (0.3, 4.0, 75.0):
        rng = random.Random(3)
        draws = [draw_poisson(rng, rate) for _ in range(100_000)]
        mean = sum(draws) / len(draws)
        check(f"Poisson mean at rate {rate}", abs(mean - rate) / rate < 0.02, f"{mean:.3f}")

    check("nearest-rank percentiles", [nearest_rank(list(range(1, 11)), p) for p in (10, 50, 90, 95, 100)]
          == [1, 5, 9, 10, 10])

    # A known seed: fixed rate and fixed loss, so only the Poisson draw (random.random) varies and
    # the percentiles are exact multiples of the loss on every Python version. They are also the
    # Poisson(2) quantiles: P(N <= 2) = 0.677, P(N <= 4) = 0.947, P(N <= 5) = 0.983.
    known ="id,freq_min,freq_likely,freq_max,loss_min,loss_likely,loss_max,source\n" \
            "T1,2,2,2,100,100,100,self-test\n"
    risks = validate(parse_rows(known, "self-test"))
    _, aggregate = simulate(risks, 5_000, 7)
    ordered = sorted(aggregate)
    got = [nearest_rank(ordered, p) for p in PERCENTILES]
    check("known seed percentiles (seed 7, 5,000 trials)", got == [200.0, 400.0, 500.0], f"{got}")

    first = run(known, "self-test", 2_000, 11, None)
    check("same seed, same output", first == run(known, "self-test", 2_000, 11, None))
    as_json = json.dumps([{"id": "T1", "freq_min": 2, "freq_likely": 2, "freq_max": 2, "loss_min": 100,
                           "loss_likely": 100, "loss_max": 100, "source": "self-test"}])
    check("JSON input gives the CSV figures", first == run(as_json, "self-test", 2_000, 11, None))

    for label, text, needle in (
        ("row without a source is refused", known.replace("self-test\n", "\n"), "row 1 (T1): no source"),
        ("likely outside the range is refused", known.replace("2,2,2", "2,5,3"), "freq_min <= freq_likely"),
        ("lognormal with zero minimum is refused",
         "id,freq_min,freq_likely,freq_max,loss_min,loss_likely,loss_max,loss_shape,source\n"
         "T2,1,1,1,0,5,10,lognormal,self-test\n", "lognormal loss needs loss_min above zero"),
    ):
        try:
            validate(parse_rows(text, "self-test"))
            check(label, False, "accepted")
        except InputError as err:
            check(label, needle in str(err), str(err))

    print(f"{'self-test passed' if not failures else f'self-test failed: {len(failures)} check(s)'}")
    return 0 if not failures else 2


# --- entry point --------------------------------------------------------------------------


def main(argv):
    parser = argparse.ArgumentParser(description="Monte Carlo loss simulation for the quantify skill.")
    parser.add_argument("input", nargs="?", help="CSV or JSON file of risks, or - for standard input")
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--trials", type=int, default=DEFAULT_TRIALS)
    parser.add_argument("--thresholds", help="comma-separated loss thresholds for the exceedance table")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)

    if args.selftest:
        return selftest()
    if not args.input:
        parser.print_usage(sys.stderr)
        return 2
    if args.trials < 1:
        print("simulate.py: --trials must be 1 or more", file=sys.stderr)
        return 2
    thresholds = None
    if args.thresholds:
        try:
            thresholds = sorted(float(t) for t in args.thresholds.split(",") if t.strip())
        except ValueError:
            print("simulate.py: --thresholds must be numbers separated by commas", file=sys.stderr)
            return 2

    if args.input == "-":
        text, name = sys.stdin.read(), "standard input"
    else:
        path = pathlib.Path(args.input)
        try:
            text = path.read_text(encoding="utf-8-sig")
        except OSError as err:
            print(f"simulate.py: cannot read {path}: {err.strerror}", file=sys.stderr)
            return 2
        name = path.name
    try:
        sys.stdout.write(run(text, name, args.trials, args.seed, thresholds))
    except InputError as err:
        print(f"simulate.py: input refused: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
