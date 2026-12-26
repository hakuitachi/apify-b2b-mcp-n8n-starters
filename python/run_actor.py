#!/usr/bin/env python3
"""Run one of the five hakuitachi Apify Actors and print its dataset items.

Usage:
  export APIFY_TOKEN=...            # your Apify API token
  python run_actor.py --list
  python run_actor.py eu-ted-tender-change-monitor
  python run_actor.py sec-form-d-funding-monitor --input my-input.json --output items.json

Without --input, the Actor runs with the preset input in examples/<slug>.json.
The token is read from the APIFY_TOKEN environment variable and sent in the
Authorization header. It is never printed.
"""

import argparse
import json
import os
import sys
from pathlib import Path


ACTORS = [
    "eu-ted-tender-change-monitor",
    "uk-tenders-change-monitor",
    "sec-form-d-funding-monitor",
    "france-company-events-monitor",
    "academic-literature-mcp",
]
EXAMPLES = Path(__file__).resolve().parent / "examples"
TIMEOUT_SECONDS = 330  # the sync endpoint waits up to 300 seconds for the run


def endpoint(slug: str) -> str:
    return f"https://api.apify.com/v2/acts/hakuitachi~{slug}/run-sync-get-dataset-items"


def load_input(slug: str, path: str | None) -> dict:
    source = Path(path) if path else EXAMPLES / f"{slug}.json"
    with source.open(encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{source} must contain a JSON object")
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("actor", nargs="?", choices=ACTORS, help="Actor slug to run")
    parser.add_argument("--list", action="store_true", help="list supported Actors and exit")
    parser.add_argument("--input", help="path to an input JSON file (default: examples/<actor>.json)")
    parser.add_argument("--output", help="write dataset items to this file instead of stdout")
    parser.add_argument("--dry-run", action="store_true", help="print the request without calling Apify")
    args = parser.parse_args()

    if args.list:
        for slug in ACTORS:
            print(f"{slug}  https://apify.com/hakuitachi/{slug}")
        return 0
    if not args.actor:
        parser.error("actor is required (or use --list)")

    try:
        payload = load_input(args.actor, args.input)
    except (OSError, ValueError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 2

    if args.dry_run:
        print(json.dumps({"method": "POST", "url": endpoint(args.actor), "body": payload}, indent=2))
        return 0

    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Set the APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 2

    import requests  # only needed for a real run

    try:
        resp = requests.post(
            endpoint(args.actor),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
            json=payload,
            timeout=TIMEOUT_SECONDS,
        )
    except requests.RequestException as exc:
        print(f"Request failed: {exc.__class__.__name__}", file=sys.stderr)
        return 1

    if resp.status_code >= 400:
        print(f"Apify returned HTTP {resp.status_code}: {resp.text[:500]}", file=sys.stderr)
        return 1

    items = resp.json()
    text = json.dumps(items, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
        print(f"Saved {len(items)} items to {args.output}", file=sys.stderr)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
