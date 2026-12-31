#!/usr/bin/env python3
"""Query and filter the CC BY 4.0 AI Video Pricing Benchmark & Model Release datasets.

Uses only the Python 3 standard library. Reads snapshots directly from `data/`.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
PRICING_CSV = DATA_DIR / "ai-video-pricing-benchmark.csv"
PRICING_JSON = DATA_DIR / "ai-video-pricing-benchmark.json"
RELEASES_CSV = DATA_DIR / "ai-video-model-releases.csv"
RELEASES_JSON = DATA_DIR / "ai-video-model-releases.json"


def _to_float(value: Any) -> float | None:
    if value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _to_int(value: Any) -> int | None:
    if value is None or value == "":
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _format_table(headers: list[str], rows: list[list[str]]) -> str:
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))
    sep = " | ".join("-" * w for w in widths)
    head = " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers))
    body = [
        " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(row))
        for row in rows
    ]
    return "\n".join([head, sep, *body])


def load_pricing_tiers(source: str) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    if source == "json":
        payload = json.loads(PRICING_JSON.read_text(encoding="utf-8"))
        rows = []
        for t in payload.get("videobaseTiers", []):
            rows.append(
                {
                    "platform": "VideoBase",
                    "model_name": t["modelName"],
                    "vendor": t.get("vendor", ""),
                    "status": t["status"],
                    "mode": t["mode"],
                    "resolution": t["resolution"],
                    "duration_sec": int(t["durationSec"]),
                    "audio": bool(t["audio"]),
                    "credits": int(t["credits"]),
                    "usd_starter": float(t["usdStarter"]),
                    "usd_pro": float(t["usdPro"]),
                    "usd_per_sec_starter": float(t["usdPerSecStarter"]),
                    "usd_per_sec_pro": float(t["usdPerSecPro"]),
                    "as_of": payload["meta"]["asOf"],
                    "source_url": t["modelUrl"],
                }
            )
        return payload["meta"], rows

    rows = []
    as_of = ""
    with PRICING_CSV.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if row["record_type"] != "videobase_tier":
                continue
            as_of = as_of or row["as_of"]
            rows.append(
                {
                    "platform": row["platform"],
                    "model_name": row["model_name"],
                    "vendor": "",
                    "status": row["status"],
                    "mode": row["mode"],
                    "resolution": row["resolution"],
                    "duration_sec": _to_int(row["duration_sec"]) or 0,
                    "audio": row["audio"].lower() == "true",
                    "credits": _to_int(row["credits"]) or 0,
                    "usd_starter": _to_float(row["usd_starter_or_entry"]) or 0.0,
                    "usd_pro": _to_float(row["usd_pro_pack"]) or 0.0,
                    "usd_per_sec_starter": _to_float(row["usd_per_sec_starter"]) or 0.0,
                    "usd_per_sec_pro": _to_float(row["usd_per_sec_pro"]) or 0.0,
                    "as_of": row["as_of"],
                    "source_url": row["source_url"],
                }
            )
    return {"asOf": as_of, "source": "csv"}, rows


def load_market_benchmarks(source: str) -> list[dict[str, Any]]:
    if source == "json":
        payload = json.loads(PRICING_JSON.read_text(encoding="utf-8"))
        return [
            {
                "platform": b["name"],
                "billing_model": b["billingModel"],
                "entry": b["entryDisplay"],
                "per_sec": b["perSecDisplay"],
                "benchmark_model": b["benchmarkModel"],
                "expiry_policy": b["expiryPolicy"],
                "as_of": b["asOf"],
                "source_url": b["sourceUrl"],
            }
            for b in payload.get("competitorBenchmarks", [])
        ]

    rows = []
    with PRICING_CSV.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if row["record_type"] != "market_benchmark":
                continue
            rows.append(
                {
                    "platform": row["platform"],
                    "billing_model": row["billing_model"],
                    "entry": row["usd_starter_or_entry"],
                    "per_sec": row["usd_per_sec_starter"],
                    "benchmark_model": row["model_name"],
                    "expiry_policy": "",
                    "as_of": row["as_of"],
                    "source_url": row["source_url"],
                }
            )
    return rows


def load_releases(source: str) -> list[dict[str, Any]]:
    if source == "json":
        payload = json.loads(RELEASES_JSON.read_text(encoding="utf-8"))
        return [
            {
                "date": e["date"],
                "vendor": e["vendor"],
                "model_name": e["modelName"],
                "event_type": e["eventType"],
                "status": e["status"],
                "current_spec": e["currentPriceOrSpec"],
                "verified_on": e["verifiedOn"],
                "source_url": e["sourceUrl"],
            }
            for e in payload.get("entries", [])
        ]

    rows = []
    with RELEASES_CSV.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            rows.append(
                {
                    "date": row["date"],
                    "vendor": row["vendor"],
                    "model_name": row["model_name"],
                    "event_type": row["event_type"],
                    "status": row["status"],
                    "current_spec": row["current_price_or_spec"],
                    "verified_on": row["verified_on"],
                    "source_url": row["source_url"],
                }
            )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Query the AI Video Pricing Benchmark & Model Release datasets (CC BY 4.0)."
    )
    parser.add_argument(
        "--source",
        choices=("json", "csv"),
        default="csv",
        help="Input snapshot format to read from data/ (default: csv).",
    )
    parser.add_argument(
        "--view",
        choices=("tiers", "market", "releases"),
        default="tiers",
        help="Dataset view to display (default: tiers).",
    )
    parser.add_argument("--status", choices=("live", "beta", "all"), default="live")
    parser.add_argument("--model", help="Case-insensitive substring filter on model name.")
    parser.add_argument("--mode", choices=("text-to-video", "image-to-video"))
    parser.add_argument("--resolution", help="Exact resolution filter, e.g. 480p, 720p, 1080p.")
    parser.add_argument("--audio", choices=("true", "false"))
    parser.add_argument("--max-usd-per-sec", type=float, help="Filter rows at or below Pro USD/sec.")
    parser.add_argument(
        "--sort",
        choices=("usd_per_sec_pro", "usd_pro", "credits", "duration_sec"),
        default="usd_per_sec_pro",
    )
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--format", choices=("table", "json"), default="table")
    args = parser.parse_args()

    if args.view == "market":
        items = load_market_benchmarks(args.source)
        if args.format == "json":
            print(json.dumps(items, indent=2))
            return 0
        headers = ["Platform", "Billing", "Entry", "Per-Sec", "As Of", "Benchmark Scope"]
        table_rows = [
            [
                i["platform"],
                i["billing_model"],
                i["entry"],
                i["per_sec"],
                i["as_of"],
                i["benchmark_model"],
            ]
            for i in items
        ]
        print(_format_table(headers, table_rows))
        return 0

    if args.view == "releases":
        items = load_releases(args.source)
        if args.model:
            needle = args.model.lower()
            items = [i for i in items if needle in i["model_name"].lower() or needle in i["vendor"].lower()]
        items = items[: args.limit]
        if args.format == "json":
            print(json.dumps(items, indent=2))
            return 0
        headers = ["Date", "Vendor", "Model", "Event", "Status", "Verified"]
        table_rows = [
            [i["date"], i["vendor"], i["model_name"], i["event_type"], i["status"], i["verified_on"]]
            for i in items
        ]
        print(_format_table(headers, table_rows))
        return 0

    meta, rows = load_pricing_tiers(args.source)
    if args.status != "all":
        rows = [r for r in rows if r["status"] == args.status]
    if args.model:
        needle = args.model.lower()
        rows = [r for r in rows if needle in r["model_name"].lower()]
    if args.mode:
        rows = [r for r in rows if r["mode"] == args.mode]
    if args.resolution:
        rows = [r for r in rows if r["resolution"].lower() == args.resolution.lower()]
    if args.audio is not None:
        want_audio = args.audio == "true"
        rows = [r for r in rows if r["audio"] is want_audio]
    if args.max_usd_per_sec is not None:
        rows = [r for r in rows if r["usd_per_sec_pro"] <= args.max_usd_per_sec]

    rows.sort(key=lambda r: (r[args.sort], r["credits"], r["model_name"]))
    rows = rows[: args.limit]

    if args.format == "json":
        print(json.dumps({"asOf": meta.get("asOf"), "count": len(rows), "tiers": rows}, indent=2))
        return 0

    headers = [
        "Model",
        "Status",
        "Mode",
        "Res",
        "Sec",
        "Audio",
        "Credits",
        "Pro ($)",
        "Starter ($)",
        "Pro $/s",
        "Starter $/s",
    ]
    table_rows = [
        [
            r["model_name"],
            r["status"],
            r["mode"],
            r["resolution"],
            str(r["duration_sec"]),
            "yes" if r["audio"] else "no",
            str(r["credits"]),
            f"{r['usd_pro']:.2f}",
            f"{r['usd_starter']:.2f}",
            f"{r['usd_per_sec_pro']:.3f}",
            f"{r['usd_per_sec_starter']:.3f}",
        ]
        for r in rows
    ]
    print(f"# AI Video Pricing Benchmark (as of {meta.get('asOf')}, source={args.source}, shown={len(rows)})")
    print(_format_table(headers, table_rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
