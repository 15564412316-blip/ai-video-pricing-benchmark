# AI Video Pricing Benchmark & Model Release Dataset (2026–2027)

*Last verified: 2027-01-01 (public pricing benchmark; 270 live tiers across 14 live engines; valid 45 days until 2027-02-15) · 2026-12-30 (model release ledger) | License: [CC BY 4.0](LICENSE)*

## Quick Answer (TL;DR)

Across publicly listed US AI video rates checked on **2027-01-01**, 720p generation ranges from **$0.110–$0.137/s** on one-time non-expiring credit packs (VideoBase, Veo 3.1 Lite 4s silent; 10 free credits after email verification + `$1.99 / 200 cr` Trial Pack + `$9.99` Starter entry; 14 live video engines starting from 40 cr on Gemini Omni Flash 1.1) to **$0.120–$0.301/s** on monthly subscriptions (Runway $15–$95/mo, Pollo AI $15–$29+/mo, Higgsfield AI $19–$129/mo) and **~$0.439/s** on usage-based developer APIs (fal.ai). OpenAI retired the Sora web/mobile apps on **2026-04-26** and the Sora API on **2026-09-24**.

---

## Public Platform Pricing Comparison (Verified 2027-01-01)

All figures below are copied directly from [`data/ai-video-pricing-benchmark.json`](data/ai-video-pricing-benchmark.json) and reflect publicly listed US pricing checked on `2027-01-01` without promotional first-month discounts.

| Platform | Billing Model | Entry / Plan Range | Benchmark $/sec | Benchmark Scope & Model | Credit Expiry & Policy | Official Source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **VideoBase (One-Time Pack)** | `one-time-pack` | Entry $9.99 once (Starter $9.99 / Popular $24.99 / Pro $59.99) | **$0.110–$0.137/s** | Lowest-cost live 720p: Veo 3.1 Lite 4s silent (55 cr) | Credits never expire · 100% auto refund on fail | [videobase.app/pricing](https://videobase.app/pricing) |
| **Runway (Standard → Max Monthly)** | `monthly-subscription` | $15–$95 / mo (Standard $15 / Pro $35 / Max $95) | **$0.120–$0.288/s** | Gen-4.5 (12 cr/s); Seedance 2.5 720p $0.300/s on Max | Monthly credit reset (Max allows 1-month rollover) | [runwayml.com/pricing](https://runwayml.com/pricing) |
| **Higgsfield AI (Starter → Ultra Monthly)** | `monthly-subscription` | $19–$129 / mo (Starter $19 / Plus $59 / Ultra $129) | **$0.301/s** | Seedance 2.5 720p w/ audio (Ultra $129/mo equivalent) | Monthly credit reset | [higgsfield.ai/pricing](https://higgsfield.ai/pricing) |
| **Pollo AI (Lite → Ultra Monthly)** | `monthly-subscription` | $15–$29+ / mo (Lite $15 / Pro $29 / Ultra $99+) | **~$0.12–$0.25/s** | 5s 720p Seedance (~40 cr) across monthly tiers | Monthly credit reset on subscription plans | [pollo.ai/pricing](https://pollo.ai/pricing) |
| **Kling AI (Standard → Pro Monthly)** | `monthly-subscription` | $8.80–$32.56 / mo (Standard $8.80 / Pro $25.99–$32.56) | **Varies by tier** | Kling native models only (660 cr Standard) | Monthly subscription reset (66 free daily non-stacking cr) | [klingai.com](https://klingai.com/) |
| **fal.ai (Agent Pro / Developer API)** | `api-usage` | API / $200/mo (Pay-as-you-go API or Agent Pro) | **~$0.439/s** | Seedance 2.5 720p web token est. (after 5% web discount) | Usage-based API billing (no creator workflow studio) | [fal.ai](https://fal.ai/) |

### Objective Best-For Split (When to Use Each Billing Model)

- **One-time non-expiring credit packs (e.g., [VideoBase](https://videobase.app/ai-video-cost-calculator))**: Best for creators and small teams producing intermittent batches across 14 live video engines (Gemini Omni Flash 1.1 from 40 cr, Veo 3.1 Lite from 55 cr, Luma Ray 3.2 from 70 cr, Kling 4.5, Seedance 2.6 + Flash, PixVerse V6 Max, Wan 3.0 Prime, MiniMax H3 Max Turbo, etc.) who want 10 free email-verified credits, a `$1.99 / 200 cr` one-time Trial Pack, upfront per-clip quotes, automatic credit refunds on confirmed failures, and zero monthly credit reset.
- **Monthly subscriptions (Runway, Higgsfield AI, Pollo AI, Kling AI)**: Best for high-volume teams generating 300+ hero 1080p clips every month where a $95–$129/mo pool lowers marginal unit cost, or creators locked into a single native studio ecosystem (such as Runway Gen-4.5 or Kling native tiers).
- **Usage-based developer APIs (fal.ai or direct vendor APIs)**: Best for engineering teams embedding programmatic REST video pipelines into automated backends where a browser creator studio is unnecessary.

---

## AI Video Model Catalog & Status Matrix (Verified 2027-01-01)

Derived strictly from [`data/ai-video-model-releases.json`](data/ai-video-model-releases.json) (`modelMatrix`, 15 entries: **14 live video engines** + 1 retired).

| Model | Vendor | Status | Verified Date | Key Specs | Credit Floor | Clip Cost (Pro → Starter) | USD/sec (Pro → Starter) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **MiniMax H3 Max Turbo** | Hailuo AI | `live` | 2027-01-01 | 480p/768p · 5–6s · 16:9 I2V / Multi T2V · Silent · Start+End | 60 cr | $0.48–$0.60 | **$0.096–$0.120/s** |
| **Gemini Omni Flash 1.1** | Google | `live` | 2027-01-01 | 360p/720p/1080p · 3–8s · 16:9/9:16 · Opt. audio | 40 cr | $0.32–$0.40 | **$0.107–$0.133/s** |
| **Veo 3.1 Lite** | Google | `live` | 2027-01-01 | 720p/1080p · 4–8s · 16:9/9:16 · Opt. audio · Start frame | 55 cr | $0.44–$0.55 | **$0.110–$0.137/s** |
| **Luma Ray 3.2** | Luma AI | `live` | 2027-01-01 | 540p/720p · 5s · 16:9/9:16/1:1 · Silent · Start+End | 70 cr | $0.56–$0.70 | **$0.112–$0.140/s** |
| **HappyWan** | Alibaba | `live` | 2027-01-01 | 480p/720p/1080p · 5–6s · 16:9/9:16/1:1 · Opt. audio · Start+End | 115 cr | $0.92–$1.15 | **$0.184–$0.230/s** |
| **PixVerse V6 Max** | PixVerse | `live` | 2027-01-01 | 360p/540p/720p · 5–8s · 16:9/9:16/1:1 · Opt. audio · Start frame | 120 cr | $0.96–$1.20 | **$0.192–$0.240/s** |
| **Wan 3.0 Prime** | Alibaba Wan | `live` | 2027-01-01 | 480p · 3–4s · 16:9/9:16/1:1 · Opt. audio · Start+End | 95 cr | $0.76–$0.95 | **$0.253–$0.316/s** |
| **Seedance 2.0 Mini** | ByteDance | `live` | 2027-01-01 | 480p/720p · 5–6s · 16:9 · Opt. audio · Start+End | 180 cr | $1.44–$1.80 | **$0.288–$0.360/s** |
| **Happy Horse 1.1** | Alibaba | `live` | 2027-01-01 | 720p/1080p · 5–6s · 16:9/9:16/1:1 · Built-in audio · Start frame | 315 cr | $2.52–$3.15 | **$0.504–$0.629/s** |
| **Kling 4.0** | Kuaishou | `live` | 2027-01-01 | 720p/1080p · 5s · Matches Frame A (I2V) · Silent · Start+End | 350 cr | $2.80–$3.50 | **$0.560–$0.699/s** |
| **Seedance 2.6 Flash** | ByteDance | `live` | 2027-01-01 | Fast Seedance 2.6 production tier | See JSON | See JSON | **$0.750–$0.937/s** |
| **Seedance 2.5** | ByteDance | `live` | 2027-01-01 | 480p · 4–5s · 16:9 · Opt. audio · Start+End | 410 cr | $3.28–$4.10 | **$0.820–$1.024/s** |
| **Kling 4.5 Preview** | Kuaishou | `live` | 2027-01-01 | Flagship Kling 4.5 production tier | See JSON | See JSON | **$0.880–$1.099/s** |
| **Seedance 2.6** | ByteDance | `live` | 2027-01-01 | Flagship Seedance 2.6 production tier | See JSON | See JSON | **$1.850–$2.310/s** |
| **Sora (Web, App & API)** | OpenAI | `retired` | 2026-09-24 | Web/App shut down 2026-04-26 · API retired 2026-09-24 | — | Discontinued by OpenAI | — |

### VideoBase One-Time Credit Pack Reference (Verified 2026-12-30)

| Pack | One-Time Price (USD) | Credits Included | USD per Credit (JSON) | Credit Expiry | Subscription Required |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Starter** | $9.99 | 1,000 | $0.00999 | Never expires | No |
| **Popular** | $24.99 | 2,800 | $0.00892 *(exact: $0.008925)* | Never expires | No |
| **Pro** | $59.99 | 7,500 | $0.00800 | Never expires | No |

Policy summary (updated `2027-01-01` production): **10 free credits after email verification** (2 FLUX keyframes), optional one-time **`$1.99 / 200 cr` Trial Pack** plus non-expiring packs (`$9.99 / 1,000`, `$24.99 / 2,800`, `$59.99 / 7,500`) via Card/Wallet (Waffo) & PayPal; zero monthly subscription; **14 live AI video engines** starting at 40 credits (`Gemini Omni Flash 1.1`), 55 credits (`Veo 3.1 Lite`), and 70 credits (`Luma Ray 3.2`), plus 5 live image/control engines, Kling Motion Control (`/ai-dance-generator`), and free browser-local tools (`/tools/ai-storyboard-generator`, `/tools/extract-video-frames`); `100%` automatic credit refund on confirmed failures.

---

## Dataset Files & Schema

All four files under [`data/`](data/) are unmodified snapshots fetched directly from VideoBase's public CC BY 4.0 endpoints:

| Local File | Canonical Live Source | Records | Contents |
| :--- | :--- | :--- | :--- |
| [`data/ai-video-pricing-benchmark.json`](data/ai-video-pricing-benchmark.json) | `https://videobase.app/data/ai-video-pricing-benchmark.json` | 3 packs · 6 market benchmarks · 270 tier rows | Full structured catalog with `meta`, `packs`, `policies`, `competitorBenchmarks`, and `videobaseTiers` |
| [`data/ai-video-pricing-benchmark.csv`](data/ai-video-pricing-benchmark.csv) | `https://videobase.app/data/ai-video-pricing-benchmark.csv` | 276 data rows (270 `videobase_tier` + 6 `market_benchmark`) | Flat tabular snapshot for spreadsheets, pandas, DuckDB, or SQL |
| [`data/ai-video-model-releases.json`](data/ai-video-model-releases.json) | `https://videobase.app/data/ai-video-model-releases.json` | 15 `modelMatrix` rows (14 live + 1 retired) · 12 `entries` | Dated model launch, billing update, and retirement ledger |
| [`data/ai-video-model-releases.csv`](data/ai-video-model-releases.csv) | `https://videobase.app/data/ai-video-model-releases.csv` | 12 data rows | Flat chronological release and retirement log with official source URLs |

---

## CLI Usage (`scripts/query_benchmark.py`)

Requires only Python 3 (zero external packages).

```bash
# 1. List the cheapest live 720p text-to-video tiers (sorted by Pro USD/sec)
python3 scripts/query_benchmark.py --status live --mode text-to-video --resolution 720p

# 2. Compare public platform benchmarks (VideoBase, Runway, Higgsfield, Pollo, Kling, fal.ai)
python3 scripts/query_benchmark.py --view market --source json

# 3. Inspect the 2026 model release and Sora retirement ledger
python3 scripts/query_benchmark.py --view releases --source csv

# 4. Filter live tiers with native audio under $0.30/sec (JSON output)
python3 scripts/query_benchmark.py --status live --audio true --max-usd-per-sec 0.30 --format json
```

---

## Methodology & Trademark Notice

- **Pricing projection**: VideoBase per-clip and per-second figures are calculated directly from the live production catalog (`1 credit = $0.00999` Starter / `$0.008925` Popular / `$0.00800` Pro; one-time non-expiring packs).
- **Third-party market snapshots**: Competitor figures reflect publicly listed US pricing checked on `2027-01-01` without promotional first-month discounts. Different models and resolutions are explicitly labeled in `benchmarkModel`; no unverified or promotional claims are substituted.
- **Release ledger verification**: Cross-platform snapshots and vendor retirements (including OpenAI's Sora web/app shutdown on `2026-04-26` and Sora API retirement on `2026-09-24`) cite official public source URLs checked on `verifiedOn`. `previousPriceOrSpec` remains `null` unless dual-date official URLs verify a change.
- **Disclosure & trademarks**: Maintained by the independent team behind [VideoBase](https://videobase.app/). OpenAI, Google, Hailuo AI, Alibaba, ByteDance, Kuaishou, Black Forest Labs, Runway, Higgsfield, Pollo AI, Kling AI, Luma, and fal.ai are trademarks of their respective owners. VideoBase is independent and not affiliated with them.

---

## Frequently Asked Questions

### What is the lowest-cost live 720p AI video option in this benchmark?
As of `2027-01-01`, the lowest per-clip live 720p floor in the VideoBase catalog is **Veo 3.1 Lite** at 720p, 4 seconds, silent (**55 credits**, **$0.44 Pro / $0.55 Starter**, **$0.110–$0.137/s**), while its 6-second silent 720p tier reaches the lowest per-second 720p rate (**80 credits**, **$0.64 Pro / $0.80 Starter**, **$0.107–$0.133/s**). Lower-resolution draft clips start at **40 credits** on **Gemini Omni Flash 1.1** (360p) and **60 credits** on **MiniMax H3 Max Turbo** (480p 5s silent, **$0.096–$0.120/s**).

### How do one-time credit packs compare to monthly AI video subscriptions?
One-time packs (such as VideoBase Starter $9.99 / Popular $24.99 / Pro $59.99) never expire unused credits and require no recurring billing, making them cost-effective for intermittent or multi-model work. Monthly subscriptions (Runway $15–$95/mo, Higgsfield AI $19–$129/mo, Pollo AI $15–$29+/mo, Kling AI $8.80–$32.56/mo) reset credits each cycle (except Runway Max's 1-month rollover) and fit teams consuming high monthly volume consistently.

### Is OpenAI Sora still available via web app or API?
No. According to OpenAI's official Help Center and API Deprecations documentation (recorded in [`data/ai-video-model-releases.csv`](data/ai-video-model-releases.csv)), OpenAI discontinued the consumer Sora web and mobile apps on **2026-04-26** and retired the Sora developer API on **2026-09-24**.

### Are all 14 models in the 2027-01-01 dataset runnable in production?
Yes. As of `2027-01-01`, all **14 video engines** across **270 configurations** in [`data/ai-video-pricing-benchmark.json`](data/ai-video-pricing-benchmark.json) (including `Gemini Omni Flash 1.1`, `Veo 3.1 Lite`, `Luma Ray 3.2`, `Kling 4.5`, `Seedance 2.6` + Flash, `PixVerse V6 Max`, `Wan 3.0 Prime`, and `MiniMax H3 Max Turbo`) are `status=live` (`betaPreviewModelCount=0`). OpenAI Sora remains marked `retired`.

### How should I cite or refresh this dataset?
Both JSON and CSV datasets are published under **CC BY 4.0**. For interactive calculations, live updates, or a visual walkthrough of the 14 live engines and calculator, see:
- Interactive Cost Calculator: [https://videobase.app/ai-video-cost-calculator](https://videobase.app/ai-video-cost-calculator)
- Live Model Release & Price Change Ledger: [https://videobase.app/ai-video-model-releases](https://videobase.app/ai-video-model-releases)
- Video Walkthrough (2 min · Chapters + Live Calculator Demo): [AI Video Generator Cost Calculator (2026) on YouTube](https://youtu.be/ELYUf7dXfac)

---

## License & Citation

This repository is licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)** — see [LICENSE](LICENSE).

```text
VideoBase (2027). AI Video Pricing Benchmark & Model Release Dataset (verified 2027-01-01).
Canonical interactive calculator: https://videobase.app/ai-video-cost-calculator
Canonical release ledger: https://videobase.app/ai-video-model-releases
License: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)
```
