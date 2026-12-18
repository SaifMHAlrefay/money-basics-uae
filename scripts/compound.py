"""Compound growth with optional monthly contributions and an inflation-adjusted result."""
import argparse


def fv(pv, rate, years, monthly=0.0, inflation=0.0):
    m = rate / 12
    n = int(round(years * 12))
    bal = pv
    for _ in range(n):
        bal = bal * (1 + m) + monthly
    # report lump-sum growth with annual compounding for the simple case
    lump_annual = pv * (1 + rate) ** years
    real = bal / (1 + inflation) ** years
    return bal, lump_annual, real, pv + monthly * n


def main():
    ap = argparse.ArgumentParser(description=__doc__ + " Rates are annual decimals, e.g. 0.07.")
    ap.add_argument("--pv", type=float, default=0.0, help="starting amount")
    ap.add_argument("--rate", type=float, help="expected annual return, e.g. 0.07")
    ap.add_argument("--years", type=float)
    ap.add_argument("--monthly", type=float, default=0.0, help="monthly contribution")
    ap.add_argument("--inflation", type=float, default=0.0, help="annual inflation for real value")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        _, lump, _, _ = fv(10000, 0.07, 20)
        assert abs(lump - 38696.84) < 0.1
        print(f"selftest ok: 10,000 at 7% for 20 years = {lump:,.0f}"); return
    if a.rate is None or a.years is None:
        ap.error("give --rate and --years (or --selftest)")
    bal, lump, real, paid = fv(a.pv, a.rate, a.years, a.monthly, a.inflation)
    if a.monthly == 0:
        print(f"Lump sum, annual compounding: {lump:,.2f}")
    print(f"Balance with monthly compounding{' and contributions' if a.monthly else ''}: {bal:,.2f}")
    print(f"Total paid in: {paid:,.2f}; growth: {bal - paid:,.2f}")
    if a.inflation:
        print(f"In today's money ({a.inflation*100:.1f}% inflation): {real:,.2f}")
    print("Illustration only; returns are not guaranteed.")


if __name__ == "__main__":
    main()
