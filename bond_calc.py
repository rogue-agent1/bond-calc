#!/usr/bin/env python3
"""Bond pricing, yield-to-maturity, and duration calculator."""
import sys

def bond_price(face, coupon_rate, ytm, periods):
    c = face * coupon_rate / 2; y = ytm / 2
    if y == 0: return c * periods + face
    pv_coupons = c * (1 - (1 + y) ** -periods) / y
    pv_face = face / (1 + y) ** periods
    return pv_coupons + pv_face

def ytm_solve(face, coupon_rate, price, periods, tol=1e-6):
    lo, hi = 0.0001, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        p = bond_price(face, coupon_rate, mid, periods)
        if abs(p - price) < tol: return mid
        if p > price: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def macaulay_duration(face, coupon_rate, ytm, periods):
    c = face * coupon_rate / 2; y = ytm / 2; price = bond_price(face, coupon_rate, ytm, periods)
    weighted = sum(t * c / (1 + y) ** t for t in range(1, periods + 1))
    weighted += periods * face / (1 + y) ** periods
    return weighted / price / 2

def modified_duration(face, coupon_rate, ytm, periods):
    return macaulay_duration(face, coupon_rate, ytm, periods) / (1 + ytm / 2)

def main():
    if len(sys.argv) < 2: print("Usage: bond_calc.py <demo|test>"); return
    if sys.argv[1] == "test":
        p = bond_price(1000, 0.05, 0.05, 20)
        assert abs(p - 1000) < 0.01  # par bond
        p2 = bond_price(1000, 0.05, 0.06, 20)
        assert p2 < 1000  # discount
        p3 = bond_price(1000, 0.05, 0.04, 20)
        assert p3 > 1000  # premium
        y = ytm_solve(1000, 0.05, 950, 20)
        assert abs(bond_price(1000, 0.05, y, 20) - 950) < 0.01
        d = macaulay_duration(1000, 0.05, 0.05, 20)
        assert 5 < d < 15
        md = modified_duration(1000, 0.05, 0.05, 20)
        assert md < d
        print("All tests passed!")
    else:
        print(f"Price: ${bond_price(1000, 0.05, 0.06, 20):.2f}")
        print(f"Duration: {macaulay_duration(1000, 0.05, 0.06, 20):.2f} years")

if __name__ == "__main__": main()
