#!/usr/bin/env python3
"""Validate structural consistency of the League archive. Not historical fact-checking.
Usage: python scripts/validate_archive.py [--source /path/to/pinned-episodes.json]
Run from any directory. Source data stays local; no network calls.
"""
import argparse
import json
import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--source", type=Path, help="Optional locally obtained upstream JSON; independently confirm its blob SHA.")
args = parser.parse_args()
index = json.loads((ROOT / "archive/episodes.json").read_text(encoding="utf-8"))
wiki = json.loads((ROOT / "archive/wiki-links.json").read_text(encoding="utf-8"))
episodes = index["episodes"]
links = wiki["links"]
errors = []

def require(condition, msg):
    if not condition:
        errors.append(msg)

ids = [e["id"] for e in episodes]
dates = [e["date"] for e in episodes]
require(len(ids) == len(set(ids)), "Duplicate episode IDs")
require(len(dates) == len(set(dates)), "Duplicate episode dates; reconcile variants explicitly")
require(all(re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) for d in dates), "Invalid date format")
require(len(episodes) == index["coverage"]["source_records"], "Episode count mismatch")
require(len(set(dates)) == index["coverage"]["unique_dates"], "Date count mismatch")
reviewed = [e for e in episodes if e["review_status"] == "transcript_reviewed"]
require(len(reviewed) == index["coverage"]["transcript_reviews"], "Transcript review count mismatch")
script_reviewed = [e for e in episodes if e["review_status"] == "script_reviewed"]
require(len(script_reviewed) == index["coverage"].get("script_reviews", 0), "Script review count mismatch")
require(len(reviewed) + len(script_reviewed) == index["coverage"].get("available_text_reviews", len(reviewed)), "Available-text review count mismatch")
for e in episodes:
    require(e["review_status"] in {"indexed_not_reviewed", "transcript_reviewed", "script_reviewed", "unavailable_documented"}, "Unknown review status: " + e["id"])
for e in reviewed + script_reviewed:
    require(bool(e.get("review_note") and e.get("themes")), "Missing analytical note/themes: " + e["id"])
require(sum(e.get("video_review_status") == "reviewed" for e in episodes) == index["coverage"]["video_reviews"], "Video count mismatch")
urls = [l["url"] for l in links]
require(len(urls) == len(set(urls)) == wiki["unique_exact_urls"], "Wiki link count mismatch")
require(wiki["source_blob_sha"] == index["source"]["blob_sha"], "Source version mismatch")
for l in links:
    require(len(l["episode_ids"]) == len(set(l["episode_ids"])), "Duplicate link episode reference: " + l["url"])
    require(set(l["episode_ids"]) <= set(ids), "Unknown episode referenced: " + l["url"])
if args.source:
    source = json.loads(args.source.read_text(encoding="utf-8"))
    src = {e["identifier"]: e for e in source}
    require(len(src) == len(source) == len(episodes), "Source record mismatch")
    require(set(src) == set(ids), "Source ID set mismatch")
    discovered = defaultdict(list)
    for e in episodes:
        s = src.get(e["id"])
        if s:
            require(s["date"] == e["date"], "Source date mismatch: " + e["id"])
            # Source index was generated with JS String.length (UTF-16 units).
            length = len(s["description"].encode("utf-16-le")) // 2
            require(length == e["source_description_html_chars"], "Source length mismatch: " + e["id"])
    for s in source:
        seen = set()
        for raw in re.findall(r'href="([^"]+)"', s["description"]):
            u = raw.replace("&amp;", "&")
            if re.search(r"zefrank\.com/thewiki", u, re.I) and u not in seen:
                discovered[u].append(s["identifier"])
                seen.add(u)
    require(set(discovered) == set(urls), "Source wiki URL set mismatch")
    for l in links:
        require(discovered.get(l["url"]) == l["episode_ids"], "Source wiki mapping mismatch: " + l["url"])
if errors:
    for error in errors:
        print("FAIL:", error)
    raise SystemExit(1)
print(f"PASS: {len(episodes)} indexed records, {len(reviewed)} transcript-like reviews, {len(script_reviewed)} script-like reviews, {len(links)} historical wiki URL strings.")
print("Structural checks only; historical authenticity, review quality, completeness and rights are not established.")
