# Lemon Squeezy 2027 Shutdown Migration & Creator Store Fee Benchmark

> **Affiliate & Partner Disclosure:** Some outbound links in this repository (`windseed.app/go/...`) are affiliate or partner links. If you sign up or subscribe through them, we may earn a commission at no extra cost to you. All platform prices, caps, and shutdown dates below were checked directly against official vendor pages on **December 29, 2026**. Verify current terms and tax rules on each vendor's official site before migrating.

Lemon Squeezy's official announcement (*"Saying goodbye to Lemon Squeezy"*) states:

> "Lemon Squeezy is no longer accepting new sign-ups and will shut down on March 31, 2027."

Source: [lemonsqueezy.com/blog/saying-goodbye-to-lemon-squeezy](https://www.lemonsqueezy.com/blog/saying-goodbye-to-lemon-squeezy)

This repository provides a reproducible, zero-dependency Python calculator and verified fee table comparing three active alternatives for digital products, templates, software downloads, and creator stores: **Sellfy**, **Gumroad**, and **Paddle**.

## Side-by-Side Pricing & Tax Model (Verified Dec 29, 2026)

| Platform | Monthly Plan (Annual / Monthly Billing) | Annual Sales Cap | Platform / Transaction Fee | Merchant of Record (Tax / VAT) | Free Trial |
| --- | --- | --- | --- | --- | --- |
| **Sellfy** ([pricing](https://sellfy.com/pricing/)) | Starter `$22 / $29` · Business `$59 / $79` · Premium `$119 / $159` | `$10k` / `$50k` / `$200k` | `0%` platform fee (plus processor fees, e.g., Stripe/PayPal) | No (you manage tax via processor) | 14 days |
| **Gumroad** ([pricing](https://gumroad.com/pricing)) | `$0/mo` | Unlimited | `10% + $0.50` direct · `30%` Discover marketplace | Yes (since Jan 1, 2025) | Pay as you go |
| **Paddle** ([pricing](https://www.paddle.com/pricing)) | `$0/mo` | Unlimited | `5% + $0.50` standard pay-as-you-go | Yes | Pay as you go |

## Monthly Cost Comparison (`calc.py` Output)

Assumptions clearly labeled:
- **Sellfy** uses **annual billing** (`$22` Starter, `$59` Business, `$119` Premium) chosen automatically by `annual_revenue = monthly_revenue * 12`, plus an **illustrative US standard Stripe card fee of `2.9% + $0.30/transaction`** (actual processor rates vary by country, card type, currency conversion, and PayPal).
- **Gumroad Direct** and **Paddle** are Merchants of Record whose headline fees include payment processing and global sales tax / VAT remittance.
- Run `python3 calc.py` locally to test your own average order value (AOV) and billing cycle.

### Scenario A: `$25` Average Order Value (Templates, Downloads, Small Plugins)

| Monthly Revenue (Tx) | Sellfy (Tier + Est. Stripe) | Gumroad Direct (MoR) | Paddle (MoR) | Lowest Raw Fee |
| ---: | ---: | ---: | ---: | --- |
| `$500` (20 tx) | Starter: **`$42.50`** (`8.5%`) | `$60.00` (`12.0%`) | **`$35.00`** (`7.0%`) | Paddle |
| `$1,000` (40 tx) | Business: `$100.00` (`10.0%`) | `$120.00` (`12.0%`) | **`$70.00`** (`7.0%`) | Paddle |
| `$2,500` (100 tx) | Business: **`$161.50`** (`6.5%`) | `$300.00` (`12.0%`) | `$175.00` (`7.0%`) | Sellfy |
| `$5,000` (200 tx) | Premium: **`$324.00`** (`6.5%`) | `$600.00` (`12.0%`) | `$350.00` (`7.0%`) | Sellfy |
| `$10,000` (400 tx) | Premium: **`$529.00`** (`5.3%`) | `$1,200.00` (`12.0%`) | `$700.00` (`7.0%`) | Sellfy |
| `$15,000` (600 tx) | Premium: **`$734.00`** (`4.9%`) | `$1,800.00` (`12.0%`) | `$1,050.00` (`7.0%`) | Sellfy |

### Scenario B: `$100` Average Order Value (Pro Packs, B2B Downloads, Higher-Ticket Tools)

| Monthly Revenue (Tx) | Sellfy (Tier + Est. Stripe) | Gumroad Direct (MoR) | Paddle (MoR) | Lowest Raw Fee |
| ---: | ---: | ---: | ---: | --- |
| `$500` (5 tx) | Starter: `$38.00` (`7.6%`) | `$52.50` (`10.5%`) | **`$27.50`** (`5.5%`) | Paddle |
| `$1,000` (10 tx) | Business: `$91.00` (`9.1%`) | `$105.00` (`10.5%`) | **`$55.00`** (`5.5%`) | Paddle |
| `$2,500` (25 tx) | Business: `$139.00` (`5.6%`) | `$262.50` (`10.5%`) | **`$137.50`** (`5.5%`) | Paddle |
| `$5,000` (50 tx) | Premium: `$279.00` (`5.6%`) | `$525.00` (`10.5%`) | **`$275.00`** (`5.5%`) | Paddle |
| `$10,000` (100 tx) | Premium: **`$439.00`** (`4.4%`) | `$1,050.00` (`10.5%`) | `$550.00` (`5.5%`) | Sellfy |
| `$15,000` (150 tx) | Premium: **`$599.00`** (`4.0%`) | `$1,575.00` (`10.5%`) | `$825.00` (`5.5%`) | Sellfy |

## Key Takeaways for Migration Planning

1. **Below `$1,000–$2,000/mo`:** Paddle usually wins on raw fees and removes global sales tax / VAT filing work.
2. **Above `$2,500/mo` on `$25` orders (or `$10,000/mo` on `$100` orders):** Sellfy's `0%` platform fee becomes noticeably cheaper in raw dollars (`$171/mo` less than Paddle and `$671/mo` less than Gumroad Direct at `$10k/mo`, `$25` AOV), assuming you are comfortable managing taxes via your own Stripe or PayPal account.
3. **Avoid the `$10k/yr` tier cliff surprise:** `$1,000/mo` equals `$12,000/yr`, which exceeds Sellfy Starter's `$10,000/yr` cap and requires the Business plan.
4. **Affiliate programs matter too:** Lemon Squeezy's built-in Affiliate Hub closes with the platform on March 31, 2027. Compare live replacement commission terms in our [Sellfy vs Lemon Squeezy](https://affledger.windseed.app/compare/sellfy-vs-lemon-squeezy) and [Sellfy vs Shopify](https://affledger.windseed.app/compare/sellfy-vs-shopify) pages.

## Run Locally

```bash
python3 calc.py
python3 calc.py --aov 49 --billing monthly
```

## Full Guides & Disclosed Partner Links

- Full 2026 guide: [Sellfy vs Gumroad vs Paddle (2026) Creator Store Pricing](https://windseed.app/blog/sellfy-vs-gumroad-paddle-2026-creator-store-pricing)
- Affiliate program comparisons: [AffLedger Lemon Squeezy Shutdown Page](https://affledger.windseed.app/programs/lemon-squeezy) · [Sellfy vs Lemon Squeezy](https://affledger.windseed.app/compare/sellfy-vs-lemon-squeezy) · [Sellfy vs Shopify](https://affledger.windseed.app/compare/sellfy-vs-shopify)
- **Try Sellfy** *(partner link — 14-day free trial, 0% platform fee)*: [windseed.app/go/sellfy](https://windseed.app/go/sellfy?from=gh-lemon-squeezy-bench&surface=github&placement=readme)
- **Try Granola** *(partner link — bot-free AI meeting notes for founder & migration calls; 1st month free offer may apply)*: [windseed.app/go/granola](https://windseed.app/go/granola?from=gh-lemon-squeezy-bench&surface=github&placement=readme)
- **Try CorpusIQ** *(partner link — read-only MCP connector for 40+ CRM & analytics tools; 30-day free trial)*: [windseed.app/go/corpusiq](https://windseed.app/go/corpusiq?from=gh-lemon-squeezy-bench&surface=github&placement=readme)

## Disclaimer

This benchmark is provided for informational comparison only and is not tax, legal, or financial advice. Always verify current pricing, payment processor fees, annual caps, and VAT/sales-tax obligations directly with each provider.

## License

MIT — see [LICENSE](LICENSE).
