"""Recompute Smart Money totals from the included Ethereum event snapshot."""

import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path

TOKENS = {
    "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48": "USDC",
    "0xdac17f958d2ee523a2206206994597c13d831ec7": "USDT",
}
WINDOWS = {
    "A": ("2021-10-01", ["2021-11-22", "2021-12-31"]),
    "B": ("2024-04-01", ["2024-04-25", "2024-05-31", "2026-07-31"]),
}


def read_events():
    with Path(__file__).with_name("events.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    keys = {(r["transaction"], r["log_index"]) for r in rows}
    if len(keys) != len(rows):
        raise ValueError("Duplicate transaction and log index")
    return rows


def report(rows, recipient, start, end):
    counts = Counter()
    totals = Counter()
    direct = []
    excluded = []
    for row in rows:
        if row["recipient"] != recipient or not start <= row["utc"][:10] <= end:
            continue
        token = TOKENS.get(row["contract"])
        if token is None:
            excluded.append(row)
            continue
        amount = Decimal(row["raw_amount"]).scaleb(-6)
        counts[token] += 1
        totals[token] += amount
        if row["direct"] == "1":
            direct.append((row["utc"], token, amount, row["transaction"]))
    fields = [f"{a} {totals[a]:,} ({counts[a]} logs)" for a in TOKENS.values()]
    print(f"{recipient} through {end}", *fields, f"direct {len(direct)}", sep=" | ")
    return direct, excluded


if __name__ == "__main__":
    events = read_events()
    for label, (start, ends) in WINDOWS.items():
        for end in ends:
            matches, rejected = report(events, label, start, end)
        for match in matches:
            print("  Direct", *match)
        if rejected:
            contracts = {r["contract"] for r in rejected}
            print(f"  Excluded {len(rejected)} ticker matches from {len(contracts)} contracts")
