#!/usr/bin/env python3
"""Check the public preview origin and exact deployed source/asset hashes."""
import argparse
import hashlib
import json
import time
from urllib.request import Request, urlopen

parser = argparse.ArgumentParser()
parser.add_argument("--sha", required=True)
args = parser.parse_args()
base = "https://jeremyhennessy.github.io/LeagueofAwesome/"
def get(path):
    url = base + path
    with urlopen(Request(url, headers={"Cache-Control": "no-cache", "User-Agent": "LeaguePreviewVerification/1.0"}), timeout=20) as response:
        if response.status != 200 or not response.geturl().startswith(base):
            raise RuntimeError("Unexpected public response for " + path)
        return response.read()
last = None
for attempt in range(6):
    try:
        manifest = json.loads(get("release.json"))
        if manifest["source_sha"] != args.sha:
            raise RuntimeError("Release SHA mismatch")
        for path in ("index.html", "style.css", "league.js", "archive/episodes.json", "archive/projects.md", "docs/MODERN_LEAGUE.html", "council/CHARTER.html", "transmissions/index.html", "news/index.html"):
            data = get(path)
            if hashlib.sha256(data).hexdigest() != manifest["files"][path]:
                raise RuntimeError("Asset hash mismatch: " + path)
        if b"Public preview" not in get(""):
            raise RuntimeError("Root page does not show preview identity")
        print("PASS: public root and nine exact release assets, source " + args.sha)
        break
    except Exception as exc:
        last = exc
        if attempt == 5:
            raise RuntimeError("Live verification failed") from last
        time.sleep(5)
