#!/usr/bin/env python3
"""Read-only browser smoke on the authorized public preview, using synthetic local drafts."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://jeremyhennessy.github.io/LeagueofAwesome/"
source = os.environ["GITHUB_SHA"]
data = json.loads((ROOT / "archive/episodes.json").read_text(encoding="utf-8"))
reviewed = sum(e["review_status"] in ("transcript_reviewed", "script_reviewed") for e in data["episodes"])
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    ctx = browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, device_scale_factor=1, has_touch=True)
    requests, errors = [], []
    ctx.on("request", lambda r: requests.append((r.method, r.url)))
    ctx.route("**/*", lambda route: route.continue_() if route.request.method == "GET" and route.request.url.startswith(BASE) else route.abort())
    page = ctx.new_page()
    page.on("pageerror", lambda error: errors.append(str(error)))
    response = page.goto(BASE, wait_until="networkidle", timeout=45000)
    assert response and response.ok
    assert page.evaluate("location.href") == BASE
    expect(page.locator("#reviewed")).to_have_text(str(reviewed))
    expect(page.locator("#total")).to_have_text(str(len(data["episodes"])))
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.get_by_label("Search episodes, dates or themes", exact=True).fill("2007-03-16")
    expect(page.locator("#episode-list")).to_contain_text("2007-03-16")
    before = len(requests)
    page.get_by_role("link", name="Plan a small act of help", exact=True).click()
    expect(page.locator("#idea")).to_have_value("Make one confusing everyday task easier")
    page.get_by_role("button", name="Draft my small experiment", exact=True).click()
    expect(page.locator("#experiment-draft")).to_contain_text("M001 proposed mission starter")
    page.get_by_role("button", name="Clear experiment fields", exact=True).click()
    page.get_by_role("link", name="Plan a shared question", exact=True).click()
    expect(page.locator("#idea")).to_have_value("Compare one everyday question from two perspectives")
    page.get_by_role("button", name="Draft my small experiment", exact=True).click()
    expect(page.locator("#experiment-draft")).to_contain_text("M002 proposed mission starter")
    assert page.evaluate("localStorage.length === 0 && sessionStorage.length === 0")
    assert len(requests) == before, requests[before:]
    assert not errors, errors
    assert all(method == "GET" and url.startswith(BASE) for method, url in requests), requests
    page.get_by_role("button", name="Clear experiment fields", exact=True).click()
    print("PASS: live mobile archive/search and two private mission starters; no extra draft requests or site storage; source preverified " + source)
    ctx.close()
    browser.close()
