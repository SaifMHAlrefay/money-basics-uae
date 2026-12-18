"""Months and total interest to clear several debts: avalanche vs snowball, with a fixed monthly budget."""
import argparse


def parse(spec):
    out = []
    for part in spec.split(","):
        name, bal, rate, minimum = part.split(":")
        out.append(dict(name=name, bal=float(bal), rate=float(rate), min=float(minimum)))
    return out


def simulate(debts, budget, order):
    ds = [dict(d) for d in debts]
    if budget < sum(d["min"] for d in ds):
        raise SystemExit("budget is below the sum of minimum payments")
    month, interest = 0, 0.0
    while any(d["bal"] > 0.005 for d in ds) and month < 1200:
        month += 1
        for d in ds:
            if d["bal"] > 0:
                i = d["bal"] * d["rate"] / 12
                d["bal"] += i; interest += i
        left = budget
        for d in ds:
            if d["bal"] > 0:
                p = min(d["min"], d["bal"]); d["bal"] -= p; left -= p
        for d in sorted([d for d in ds if d["bal"] > 0], key=order):
            p = min(left, d["bal"]); d["bal"] -= p; left -= p
            if left <= 0:
                break
    return month, interest


def main():
    ap = argparse.ArgumentParser(description=__doc__ + ' Format: "name:balance:annual_rate:minimum,..."')
    ap.add_argument("--debts")
    ap.add_argument("--budget", type=float, help="total monthly amount for all debts")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        d = parse("card:8000:0.36:300,loan:20000:0.08:600")
        ma, ia = simulate(d, 1200, lambda x: -x["rate"])
        ms, is_ = simulate(d, 1200, lambda x: x["bal"])
        assert ia <= is_ + 1e-6 and ma > 0
        print(f"selftest ok: avalanche {ma} months, interest {ia:,.0f}"); return
    if not a.debts or a.budget is None:
        ap.error("give --debts and --budget (or --selftest)")
    d = parse(a.debts)
    for label, key in (("Avalanche (highest rate first)", lambda x: -x["rate"]),
                       ("Snowball (smallest balance first)", lambda x: x["bal"])):
        m, i = simulate(d, a.budget, key)
        print(f"{label:36} {m:4d} months, total interest {i:,.0f}")
    print("Illustration only; check your lender's actual terms and fees.")


if __name__ == "__main__":
    main()
