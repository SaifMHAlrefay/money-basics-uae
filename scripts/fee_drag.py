"""Compare ending values under two annual fee levels to show the cost of fees."""
import argparse


def end_value(pv, gross, fee, years):
    return pv * (1 + gross - fee) ** years


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pv", type=float, default=10000)
    ap.add_argument("--gross", type=float, default=0.07, help="gross annual return before fees")
    ap.add_argument("--fee-a", type=float, default=0.002, help="lower annual fee, e.g. 0.002")
    ap.add_argument("--fee-b", type=float, default=0.015, help="higher annual fee, e.g. 0.015")
    ap.add_argument("--years", type=float, default=30)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        A = end_value(10000, 0.07, 0.002, 30); B = end_value(10000, 0.07, 0.015, 30)
        assert abs(A - 71968) < 1 and abs(B - 49840) < 1 and 0.30 < 1 - B / A < 0.32
        print(f"selftest ok: {A:,.0f} vs {B:,.0f} ({(1-B/A)*100:.0f}% less)"); return
    A = end_value(a.pv, a.gross, a.fee_a, a.years); B = end_value(a.pv, a.gross, a.fee_b, a.years)
    print(f"Fee {a.fee_a*100:.2f}%: {A:,.0f}   Fee {a.fee_b*100:.2f}%: {B:,.0f}")
    print(f"Higher fee costs {A - B:,.0f} ({(1 - B/A)*100:.0f}% of the ending value).")


if __name__ == "__main__":
    main()
