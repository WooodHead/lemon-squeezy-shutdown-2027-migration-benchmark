#!/usr/bin/env python3
"""Zero-dependency creator store fee calculator (verified Dec 29, 2026)."""

import argparse

DEFAULT_REVENUES = [500, 1000, 2500, 5000, 10000, 15000]


def sellfy_tier(annual_rev: float, billing: str) -> tuple[str, float]:
    """Return (tier_name, monthly_subscription_usd) based on Sellfy annual caps."""
    if annual_rev <= 10_000:
        return ("Starter", 22.0 if billing == "annual" else 29.0)
    if annual_rev <= 50_000:
        return ("Business", 59.0 if billing == "annual" else 79.0)
    if annual_rev <= 200_000:
        return ("Premium", 119.0 if billing == "annual" else 159.0)
    return ("Premium+*", 119.0 if billing == "annual" else 159.0)


def compare(aov: float, billing: str, stripe_pct: float, stripe_fixed: float) -> None:
    print(f"AOV: ${aov:.2f} | Sellfy billing: {billing} | Est. Stripe: {stripe_pct*100:.1f}% + ${stripe_fixed:.2f}/tx")
    print("-" * 102)
    print(f"{'Monthly Rev':>12} | {'Tx':>4} | {'Sellfy (Sub+Stripe)':>28} | {'Gumroad Direct':>18} | {'Paddle':>16} | {'Lowest':>7}")
    print("-" * 102)
    for rev in DEFAULT_REVENUES:
        tx = rev / aov
        tier, sub = sellfy_tier(rev * 12, billing)
        sellfy_total = sub + rev * stripe_pct + tx * stripe_fixed
        gumroad_total = rev * 0.10 + tx * 0.50
        paddle_total = rev * 0.05 + tx * 0.50
        winner = min(
            [("Sellfy", sellfy_total), ("Gumroad", gumroad_total), ("Paddle", paddle_total)],
            key=lambda x: x[1],
        )[0]
        sf_col = f"{tier}: ${sellfy_total:,.2f} ({sellfy_total/rev*100:.1f}%)"
        gr_col = f"${gumroad_total:,.2f} ({gumroad_total/rev*100:.1f}%)"
        pd_col = f"${paddle_total:,.2f} ({paddle_total/rev*100:.1f}%)"
        print(f"${rev:>11,} | {tx:>4.0f} | {sf_col:>28} | {gr_col:>18} | {pd_col:>16} | {winner:>7}")
    print()


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare Sellfy, Gumroad, and Paddle fees.")
    parser.add_argument("--aov", type=float, default=None, help="Average order value in USD (default: runs $25 and $100)")
    parser.add_argument("--billing", choices=["annual", "monthly"], default="annual", help="Sellfy billing cycle")
    parser.add_argument("--stripe-pct", type=float, default=0.029, help="Estimated processor percentage fee (default: 0.029)")
    parser.add_argument("--stripe-fixed", type=float, default=0.30, help="Estimated processor fixed fee per tx (default: 0.30)")
    args = parser.parse_args()

    aovs = [args.aov] if args.aov else [25.0, 100.0]
    for aov in aovs:
        if aov <= 0:
            raise SystemExit("AOV must be greater than 0.")
        compare(aov, args.billing, args.stripe_pct, args.stripe_fixed)


if __name__ == "__main__":
    main()
