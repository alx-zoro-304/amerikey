#!/usr/bin/env python3
"""Sync the catalogue prices from the live AMRIEKY Odoo store.

The public Odoo shop is the source of truth for product names and EGP
prices. This script reads every product card from the shop listing,
matches it to the ids in ``data.py`` and reports (or applies) any price
differences.

Usage:
    python3 sync_prices.py --check
    python3 sync_prices.py
    python3 sync_prices.py --csv deliverables/AMRIEKY-Price-Audit.csv
"""

from __future__ import annotations

import argparse
import csv
import html
import re
import sys
import urllib.request
from pathlib import Path

BASE = "https://amrikey1.odoo.com"
SHOP = BASE + "/shop?order=name+asc"
USER_AGENT = "Mozilla/5.0 (AMRIEKY price sync)"
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data.py"

CARD_SPLIT = '<form action="/shop/cart/update"'
RE_ID = re.compile(r'name="product_template_id"[^>]*value="(\d+)"')
RE_NAME = re.compile(r'itemprop="name"[^>]*content="([^"]*)"')
RE_PRICE = re.compile(r'itemprop="price"[^>]*>([\d.,]+)</span>')
RE_RAW = re.compile(
    r'^(\s*\("(?P<id>\d+)",\s*"[^"]*",\s*"[^"]*",\s*"[^"]*",\s*)'
    r'(?P<price>\d+)(,\s*"[^"]*"\),)'
)


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=40) as response:
        return response.read().decode("utf-8", "replace")


def scrape_odoo() -> dict[str, dict]:
    products: dict[str, dict] = {}
    page = 1
    while page <= 20:
        url = SHOP if page == 1 else f"{BASE}/shop/page/{page}?order=name+asc"
        page_html = fetch(url)
        cards = page_html.split(CARD_SPLIT)[1:]
        if not cards:
            break
        for card in cards:
            mid = RE_ID.search(card)
            mname = RE_NAME.search(card)
            mprice = RE_PRICE.search(card)
            if not (mid and mname and mprice):
                continue
            price_text = mprice.group(1).replace(",", "")
            price = int(round(float(price_text)))
            products[mid.group(1)] = {
                "name": html.unescape(mname.group(1)).strip(),
                "price": price,
            }
        page += 1
    return products


def local_products() -> dict[str, dict]:
    # Import lazily so this script also works before data.py is edited.
    sys.path.insert(0, str(ROOT))
    import data  # noqa: WPS433 (local import is intentional)

    return {
        str(p["id"]): {"name": p["name"], "price": int(p["price"])}
        for p in data.PRODUCTS
    }


def update_data(prices: dict[str, int]) -> list[tuple[str, int, int]]:
    lines = DATA.read_text(encoding="utf-8").splitlines(keepends=True)
    changed: list[tuple[str, int, int]] = []
    for index, line in enumerate(lines):
        match = RE_RAW.match(line)
        if not match:
            continue
        pid = match.group("id")
        if pid not in prices:
            continue
        old = int(match.group("price"))
        new = prices[pid]
        if old == new:
            continue
        lines[index] = (
            line[: match.start("price")]
            + str(new)
            + line[match.end("price") :]
        )
        changed.append((pid, old, new))
    if changed:
        DATA.write_text("".join(lines), encoding="utf-8")
    return changed


def write_csv(path: Path, odoo: dict[str, dict], local: dict[str, dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            ["id", "odoo_name", "odoo_price_egp", "site_name", "site_price_egp", "match"]
        )
        for pid in sorted(odoo, key=lambda value: int(value)):
            item = odoo[pid]
            site = local.get(pid, {})
            site_price = site.get("price")
            writer.writerow(
                [
                    pid,
                    item["name"],
                    item["price"],
                    site.get("name", "MISSING"),
                    site_price if site_price is not None else "MISSING",
                    "YES" if site_price == item["price"] else "NO",
                ]
            )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="report differences without changing data.py",
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=None,
        help="write a price audit CSV to this path",
    )
    args = parser.parse_args()

    odoo = scrape_odoo()
    local = local_products()
    print(f"Odoo products: {len(odoo)} | site products: {len(local)}")

    missing_site = sorted(set(odoo) - set(local), key=int)
    missing_odoo = sorted(set(local) - set(odoo), key=int)
    differences = {
        pid: (local[pid]["price"], item["price"])
        for pid, item in odoo.items()
        if pid in local and local[pid]["price"] != item["price"]
    }

    if missing_site:
        print("Missing on site:", ", ".join(missing_site))
    if missing_odoo:
        print("Missing in Odoo shop:", ", ".join(missing_odoo))
    if differences:
        print("Price differences (site -> Odoo):")
        for pid, (old, new) in sorted(differences.items(), key=lambda pair: int(pair[0])):
            print(f"  {pid}: {local[pid]['name']} — {old} -> {new}")
    else:
        print("All matched product prices are identical to the Odoo store.")

    if args.csv:
        write_csv(args.csv, odoo, local)
        print(f"Audit CSV: {args.csv}")

    if args.check:
        return 0

    changed = update_data({pid: item["price"] for pid, item in odoo.items()})
    if changed:
        print("Updated data.py:")
        for pid, old, new in changed:
            print(f"  {pid}: {old} -> {new}")
    else:
        print("data.py already up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
