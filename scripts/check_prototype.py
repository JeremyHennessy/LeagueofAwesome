#!/usr/bin/env python3
"""Exercise the actual static League prototype against the current checkout.
Requires Playwright and Chromium. No deployment, accounts or external requests.
"""
import json
import os
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
index = json.loads((ROOT / "archive/episodes.json").read_text(encoding="utf-8"))
episodes = index["episodes"]
reviewed = sum(e["review_status"] in ("transcript_reviewed", "script_reviewed") for e in episodes)
unreviewed = sum(e["review_status"] == "indexed_not_reviewed" for e in episodes)
scripts = sum(e["review_status"] == "script_reviewed" for e in episodes)
video = sum(e["video_review_status"] == "reviewed" for e in episodes)
projects = len([x for x in (ROOT / "archive/projects.md").read_text(encoding="utf-8").splitlines() if x.startswith("| ")]) - 1
assert len(episodes) > 24 and projects > 0

class Handler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

serve_root = Path(os.environ.get("LEAGUE_QA_SERVE_ROOT", str(ROOT))).resolve()
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(serve_root)))
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
origin = f"http://127.0.0.1:{server.server_port}"
url = origin + os.environ.get("LEAGUE_QA_ENTRY_PATH", "/prototype/")
checks = []
screenshot_dir = os.environ.get("LEAGUE_QA_SCREENSHOTS")
if screenshot_dir:
    Path(screenshot_dir).mkdir(parents=True, exist_ok=True)

def capture(page, name):
    if screenshot_dir:
        page.screenshot(path=str(Path(screenshot_dir) / name), animations="disabled", full_page=False)

def passed(label):
    checks.append(label)
    print("PASS:", label, flush=True)

def monitor(context):
    requests = []
    context.on("request", lambda r: requests.append((r.method, r.url)))
    context.route("**/*", lambda route: route.continue_() if route.request.url.startswith(origin + "/") else route.abort())
    return requests

try:
    with sync_playwright() as p:
        options = {"headless": True}
        if os.environ.get("CHROMIUM_EXECUTABLE"):
            options["executable_path"] = os.environ["CHROMIUM_EXECUTABLE"]
        browser = p.chromium.launch(**options)
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        requests = monitor(ctx)
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        response = page.goto(url)
        assert response is not None and response.ok
        expect(page.locator("#total")).to_have_text(str(len(episodes)))
        expect(page.locator("#reviewed")).to_have_text(str(reviewed))
        expect(page.locator("#video")).to_have_text(str(video))
        expect(page.locator("#projects-total")).to_have_text(str(projects))
        passed("Actual HTTP page and current archive coverage")
        capture(page, "desktop-1440x900.png")
        if screenshot_dir and os.environ.get("LEAGUE_QA_SERVE_ROOT"):
            for section in ("missions", "power", "braincrack", "field", "archives", "council"):
                page.locator("#" + section).evaluate("el => el.scrollIntoView({block: 'start'})")
                capture(page, f"desktop-{section}.png")
            page.evaluate("window.scrollTo(0, 0)")
        expect(page.locator("#episode-list .result")).to_have_count(24)
        page.locator("#more").click()
        expect(page.locator("#episode-list .result")).to_have_count(48)
        passed("Episode pagination")
        search = page.get_by_label("Search episodes, dates or themes", exact=True)
        first_date = episodes[0]["date"]
        search.fill(first_date)
        expect(page.locator("#episode-list")).to_contain_text(episodes[0]["id"])
        search.fill("unlikely-exact-test-no-matches-7f1c2")
        expect(page.locator("#episode-list .result")).to_have_count(0)
        expect(page.locator("#episode-count")).to_have_text("Showing 0 of 0 matching records.")
        expect(page.locator("#more")).to_be_hidden()
        passed("Date search and empty search")
        search.fill("")
        filt = page.get_by_label("Review status", exact=True)
        for status, expected in (("reviewed", reviewed), ("indexed_not_reviewed", unreviewed), ("script_reviewed", scripts)):
            filt.select_option(status)
            expect(page.locator("#episode-count")).to_have_text(f"Showing {min(24, expected)} of {expected} matching records.")
        passed("All review filters")
        filt.select_option("all")
        page.get_by_label("Search historical projects and motifs", exact=True).fill("Earth Sandwich")
        expect(page.locator("#project-list h3").filter(has_text="Earth Sandwich").first).to_be_visible()
        page.get_by_label("Search historical projects and motifs", exact=True).fill("")
        expect(page.locator("#project-list .result")).to_have_count(projects)
        passed("Project search and complete register")
        if os.environ.get("LEAGUE_QA_SERVE_ROOT"):
            journal = json.loads((ROOT / "council/transmissions.json").read_text(encoding="utf-8"))["entries"]
            latest = journal[-1]
            expect(page.get_by_role("heading", level=1)).to_have_text(latest["title"])
            expect(page.locator("#dispatch-title")).to_have_text(latest["title"])
            for paragraph in latest["paragraphs"]:
                expect(page.locator("#dispatch")).to_contain_text(paragraph)
            expect(page.get_by_role("link", name="Permanent link", exact=True)).to_have_attribute("href", "transmissions/#" + latest["id"])
            journal_page = ctx.new_page()
            journal_page.goto(url + "transmissions/")
            expect(journal_page.get_by_role("heading", level=1)).to_have_text("Transmissions")
            expect(journal_page.locator("article")).to_have_count(len(journal))
            for entry in journal:
                expect(journal_page.locator('article[id="' + entry["id"] + '"] h2')).to_have_text(entry["title"])
            assert journal_page.locator("article").first.get_attribute("id") == latest["id"]
            journal_page.close()
            passed("Canonical latest transmission, permanent links and complete editorial memory")
            feed = json.loads((ROOT / "council/interesting.json").read_text(encoding="utf-8"))["entries"]
            expect(page.locator("#news")).to_contain_text("The World Is Still Interesting")
            expect(page.locator("#news article")).to_have_count(min(3, len(feed)))
            news_page = ctx.new_page()
            news_page.goto(url + "news/")
            expect(news_page.get_by_role("heading", level=1)).to_have_text("The World Is Still Interesting")
            expect(news_page.locator("article")).to_have_count(len(feed))
            for story in feed:
                card = news_page.locator('article[id="' + story["id"] + '"]')
                expect(card.get_by_role("heading", level=3)).to_have_text(story["title"])
                expect(card.get_by_role("link")).to_have_attribute("href", story["url"])
                expect(card).to_contain_text(story["date"])
            news_page.close()
            passed("Real dated Council news feed and exact source links")
            from urllib.parse import urlsplit
            local_links = page.locator("a[href]").evaluate_all("(links) => links.map(a => a.href)")
            for target in sorted(set(local_links)):
                parts = urlsplit(target)
                if target.startswith(origin + "/") and parts.path != urlsplit(url).path:
                    response = ctx.request.get(target.split("#")[0])
                    assert response.ok, f"Broken packaged link: {target}"
            dossier = page.get_by_role("link", name="Research dossier", exact=True).first.get_attribute("href")
            assert dossier.endswith(".html"), dossier
            ref = ctx.new_page()
            ref.goto(url + dossier)
            expect(ref.get_by_role("link", name="Return to the League")).to_be_visible()
            expect(ref.get_by_role("main")).to_be_visible()
            ref.close()
            passed("Packaged root reference and dossier links")
        expect(page.locator("#power-export")).to_be_disabled()
        expect(page.locator("#experiment-export")).to_be_disabled()
        before = len(requests)
        page.get_by_label("Something I can offer", exact=True).fill("Explain an idea")
        page.get_by_label("Who or what could benefit?", exact=True).fill("A learner")
        page.get_by_label("One small next step", exact=True).fill("Write a short guide")
        page.get_by_role("button", name="Create my private draft").click()
        expect(page.locator("#draft")).to_have_value("My power move: Explain an idea\nWho or what it could help: A learner\nOne small next step: Write a short guide")
        assert len(requests) == before, requests[before:]
        assert page.evaluate("localStorage.length === 0 && sessionStorage.length === 0")
        assert not any(not u.startswith(origin + "/") or m != "GET" for m, u in requests), requests
        passed("Private draft: no submission or browser storage")
        expect(page.locator("#power-export")).to_be_enabled()
        with page.expect_download() as power_download:
            page.get_by_role("button", name="Keep my Power Move as a text file", exact=True).click()
        saved_power = power_download.value
        assert saved_power.suggested_filename == "league-power-move.txt"
        assert saved_power.path().read_text(encoding="utf-8") == page.locator("#draft").input_value()
        assert len(requests) == before, requests[before:]
        assert page.evaluate("localStorage.length === 0 && sessionStorage.length === 0")
        passed("Power Move export: exact local text, no submission or storage by site")
        before_experiment = len(requests)
        page.get_by_role("link", name="Plan a private experiment", exact=True).click()
        expect(page.locator("#braincrack")).to_be_visible()
        assert page.evaluate("location.hash") == "#braincrack"
        page.get_by_role("button", name="Draft my small experiment", exact=True).click()
        expect(page.locator("#experiment-draft")).to_have_value("")
        page.get_by_label("The idea I have been putting off", exact=True).fill("Make a guide")
        page.get_by_label("The smallest safe thing I can try", exact=True).fill("Rewrite one public instruction")
        page.get_by_label("Time I can comfortably set aside", exact=True).select_option("15 minutes")
        page.get_by_label("What would help me learn?", exact=True).fill("Compare the two versions")
        page.get_by_label("Permission or limit to respect (optional)", exact=True).fill("Use public material only")
        page.get_by_role("button", name="Draft my small experiment", exact=True).click()
        draft = page.locator("#experiment-draft").input_value()
        assert "Idea: Make a guide" in draft and "First test: Rewrite one public instruction" in draft
        assert "Time box: 15 minutes" in draft and "Evidence to look for: Compare the two versions" in draft
        assert "Limits / permission: Use public material only" in draft and "Status: Draft only" in draft
        expect(page.locator("#experiment-status")).to_have_text("Draft ready. Nothing was sent or saved.")
        assert len(requests) == before_experiment, requests[before_experiment:]
        assert page.evaluate("localStorage.length === 0 && sessionStorage.length === 0")
        passed("Private Braincrack experiment: navigation, required input, draft and no submission")
        expect(page.locator("#experiment-export")).to_be_enabled()
        with page.expect_download() as experiment_download:
            page.get_by_role("button", name="Keep my experiment as a text file", exact=True).click()
        saved_experiment = experiment_download.value
        assert saved_experiment.suggested_filename == "league-experiment.txt"
        assert saved_experiment.path().read_text(encoding="utf-8") == draft
        assert len(requests) == before_experiment, requests[before_experiment:]
        assert page.evaluate("localStorage.length === 0 && sessionStorage.length === 0")
        passed("Braincrack export: exact local text, no submission or storage by site")
        page.get_by_role("button", name="Clear experiment fields", exact=True).click()
        for field in ("idea", "trial", "evidence", "boundary", "experiment-draft"):
            expect(page.locator("#" + field)).to_have_value("")
        expect(page.locator("#experiment-export")).to_be_disabled()
        expect(page.locator("#timebox")).to_have_value("30 minutes")
        expect(page.locator("#experiment-status")).to_have_text("Experiment fields cleared.")
        assert len(requests) == before_experiment
        passed("Experiment reset and privacy")
        page.get_by_role("link", name="Plan a small act of help", exact=True).click()
        assert page.evaluate("location.hash") == "#braincrack"
        expect(page.locator("#idea")).to_have_value("Make one confusing everyday task easier")
        expect(page.locator("#timebox")).to_have_value("15 minutes")
        expect(page.locator("#experiment-draft")).to_have_value("")
        expect(page.locator("#experiment-export")).to_be_disabled()
        page.locator("#idea").fill("My own edited helpful idea")
        page.get_by_role("link", name="Plan a shared question", exact=True).click()
        expect(page.locator("#idea")).to_have_value("My own edited helpful idea")
        expect(page.locator("#experiment-status")).to_contain_text("existing plan was preserved")
        page.get_by_role("button", name="Draft my small experiment", exact=True).click()
        draft = page.locator("#experiment-draft").input_value()
        assert "M001 proposed mission starter" in draft and "My own edited helpful idea" in draft
        page.get_by_role("link", name="Plan a shared question", exact=True).click()
        expect(page.locator("#experiment-draft")).to_have_value(draft)
        page.get_by_role("button", name="Clear experiment fields", exact=True).click()
        page.get_by_role("link", name="Plan a shared question", exact=True).click()
        expect(page.locator("#idea")).to_have_value("Compare one everyday question from two perspectives")
        page.get_by_role("button", name="Draft my small experiment", exact=True).click()
        draft = page.locator("#experiment-draft").input_value()
        assert "M002 proposed mission starter" in draft and "Two source-linked perspectives" in draft
        with page.expect_download() as mission_download:
            page.get_by_role("button", name="Keep my experiment as a text file", exact=True).click()
        assert mission_download.value.path().read_text(encoding="utf-8") == draft
        page.get_by_role("button", name="Clear experiment fields", exact=True).click()
        assert len(requests) == before_experiment, requests[before_experiment:]
        assert page.evaluate("localStorage.length === 0 && sessionStorage.length === 0")
        passed("Mission starters: editable local plans, preservation, reset and export")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert not errors, errors
        passed("Desktop width and no uncaught page errors")
        # Fresh page: keyboard navigation and responsive layouts.
        for width in (390, 320):
            mobile = browser.new_context(viewport={"width": width, "height": 844}, is_mobile=True, device_scale_factor=1, has_touch=True)
            monitor(mobile)
            mp = mobile.new_page()
            mp.goto(url)
            expect(mp.locator("#total")).to_have_text(str(len(episodes)))
            assert mp.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"Horizontal overflow at {width}px"
            expect(mp.get_by_role("heading", level=1)).to_be_visible()
            capture(mp, f"mobile-{width}x844.png")
            if screenshot_dir and os.environ.get("LEAGUE_QA_SERVE_ROOT"):
                for section in ("missions", "power", "braincrack", "field", "archives", "council"):
                    mp.locator("#" + section).evaluate("el => el.scrollIntoView({block: 'start'})")
                    capture(mp, f"mobile-{width}-{section}.png")
            mobile.close()
        passed("Responsive width at 390px and 320px")
        fresh = ctx.new_page()
        fresh.goto(url)
        fresh.keyboard.press("Tab")
        expect(fresh.get_by_role("link", name="Skip to content")).to_be_focused()
        fresh.keyboard.press("Enter")
        assert fresh.evaluate("location.hash") == "#main"
        passed("Keyboard skip link")
        expect(fresh.get_by_role("banner")).to_have_count(1)
        expect(fresh.get_by_role("main")).to_have_count(1)
        expect(fresh.get_by_role("contentinfo")).to_have_count(1)
        expect(fresh.get_by_role("navigation", name="Main navigation")).to_have_count(1)
        expect(fresh.get_by_role("heading", level=1)).to_have_count(1)
        expect(fresh.get_by_role("status")).to_have_count(3)
        assert fresh.evaluate("""() => {
            const ids = [...document.querySelectorAll("[id]")].map(e => e.id);
            return ids.length === new Set(ids).size &&
                [...document.querySelectorAll("input, select, textarea")].every(e => e.labels && e.labels.length > 0) &&
                [...document.querySelectorAll('a[href^="#"]')].every(a => document.getElementById(a.getAttribute("href").slice(1)));
        }"""), "Duplicate IDs, missing control labels, or broken fragment targets"
        passed("Semantic landmarks, labels, status regions and fragment targets")
        # Start at the workshop, then complete its controls using the keyboard alone.
        fresh.get_by_label("Something I can offer", exact=True).focus()
        fresh.keyboard.insert_text("Make a guide")
        fresh.keyboard.press("Tab")
        expect(fresh.get_by_label("Who or what could benefit?", exact=True)).to_be_focused()
        fresh.keyboard.insert_text("A newcomer")
        fresh.keyboard.press("Tab")
        expect(fresh.get_by_label("One small next step", exact=True)).to_be_focused()
        fresh.keyboard.insert_text("Write one clear instruction")
        fresh.keyboard.press("Tab")
        expect(fresh.get_by_role("button", name="Create my private draft", exact=True)).to_be_focused()
        assert fresh.evaluate("""() => {
            const style = getComputedStyle(document.activeElement);
            return style.outlineStyle !== "none" && parseFloat(style.outlineWidth) > 0;
        }"""), "Keyboard focus indicator missing"
        fresh.keyboard.press("Enter")
        expect(fresh.locator("#draft")).to_have_value("My power move: Make a guide\nWho or what it could help: A newcomer\nOne small next step: Write one clear instruction")
        fresh.keyboard.press("Tab")
        expect(fresh.locator("#draft")).to_be_focused()
        fresh.keyboard.press("Tab")
        expect(fresh.locator("#power-export")).to_be_focused()
        assert fresh.evaluate("localStorage.length === 0 && sessionStorage.length === 0")
        passed("Keyboard-only Power Move workflow and visible focus style")
        # Simulate an unavailable archive without performing any external fetch.
        failure = browser.new_context()
        monitor(failure)
        failure.route("**/archive/episodes.json", lambda route: route.fulfill(status=503, body="Unavailable"))
        fp = failure.new_page()
        fp.goto(url)
        expect(fp.locator("#episode-count")).to_contain_text("Archive could not load.")
        expect(fp.locator("#project-count")).to_contain_text("Project data could not load.")
        passed("Explicit archive fetch failure")
        failure.close()
        ctx.close()
        browser.close()
finally:
    server.shutdown()
    server.server_close()
    thread.join(timeout=2)
print(f"PASS: {len(checks)} browser check groups. No full accessibility audit, public deployment or live community implied.")
