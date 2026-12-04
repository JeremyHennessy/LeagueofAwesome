#!/usr/bin/env python3
"""Build an allowlisted, portable public preview from canonical repository files."""
import argparse
import hashlib
import html
import json
import posixpath
import re
import shutil
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit, urlunsplit, quote
import markdown
from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--sha", required=True, help="Exact checked-out Git commit")
args = parser.parse_args()
if not re.fullmatch(r"[0-9a-f]{40}", args.sha):
    parser.error("--sha must be a full Git SHA")
out = args.output.resolve()
if out == ROOT or ROOT.is_relative_to(out) or (out.exists() and any(out.iterdir())):
    parser.error("Output must be a new or empty directory, never the repository root")
out.mkdir(parents=True, exist_ok=True)
raw = {"archive/episodes.json", "archive/projects.md", "archive/wiki-links.json"}
docs = {
    "docs/MODERN_LEAGUE.md", "docs/SOURCE_REGISTER.md", "docs/STATUS.md",
    "docs/REQUIREMENTS.md", "docs/VERIFICATION.md", "docs/PAGES_DELIVERY.md",
    "council/CHARTER.md", "council/DECISIONS.md", "council/CONTRIBUTOR_COMPACT.md",
    "archive/lore.md", "archive/projects.md", "archive/voices.md",
    "archive/culture/participatory-model.md",
}
docs.update(path.relative_to(ROOT).as_posix() for path in (ROOT / "archive/projects").glob("P[0-9][0-9][0-9]-*.md"))
public = raw | docs
def put(rel, content):
    dest = out / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8")
def copy(rel):
    dest = out / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / rel, dest)
for rel in sorted(public):
    if not (ROOT / rel).is_file():
        raise RuntimeError("Missing allowlisted source: " + rel)
for rel in sorted(raw):
    copy(rel)
def page_link(rel, href):
    parts = urlsplit(href)
    if parts.scheme:
        return href if parts.scheme in ("https", "http", "mailto") else "#"
    if parts.netloc or parts.path.startswith("/"):
        return "#"
    if not parts.path:
        return href
    target = posixpath.normpath(posixpath.join(posixpath.dirname(rel), parts.path))
    if target.startswith("../") or target == "..":
        return "#"
    if target in docs:
        path = posixpath.relpath(str(PurePosixPath(target).with_suffix(".html")), posixpath.dirname(rel) or ".")
    elif target in raw:
        path = posixpath.relpath(target, posixpath.dirname(rel) or ".")
    elif (ROOT / target).is_file():
        path = "https://github.com/JeremyHennessy/LeagueofAwesome/blob/" + args.sha + "/" + quote(target)
    else:
        # Preserve unresolved research links as source pointers, not broken local pages.
        path = "https://github.com/JeremyHennessy/LeagueofAwesome/tree/" + args.sha + "/" + quote(target)
    return urlunsplit(("", "", path, parts.query, parts.fragment))
class Rewrite(Treeprocessor):
    def __init__(self, md, rel):
        super().__init__(md)
        self.rel = rel
    def run(self, root):
        for el in root.iter("a"):
            el.set("href", page_link(self.rel, el.get("href", "")))
        # Reference pages contain original text, not third-party embedded images.
        for el in root.iter("img"):
            el.tag = "span"
            el.text = el.get("alt", "Image reference")
            el.attrib.clear()
        return root
class Links(Extension):
    def __init__(self, rel):
        super().__init__()
        self.rel = rel
    def extendMarkdown(self, md):
        md.treeprocessors.register(Rewrite(md, self.rel), "league-links", 5)
for rel in sorted(docs):
    source = (ROOT / rel).read_text(encoding="utf-8")
    title = next((line.lstrip("# ").strip() for line in source.splitlines() if line.startswith("# ")), PurePosixPath(rel).stem)
    # Escape raw markup before Markdown rendering; no user-submitted content or remote scripts.
    body = markdown.markdown(source.replace("<", "&lt;").replace(">", "&gt;"),
                             extensions=["tables", Links(rel)])
    back = posixpath.relpath("index.html", posixpath.dirname(rel) or ".")
    css = posixpath.relpath("style.css", posixpath.dirname(rel) or ".")
    extra = posixpath.relpath("reference.css", posixpath.dirname(rel) or ".")
    put(str(PurePosixPath(rel).with_suffix(".html")),
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>' + html.escape(title) + ' — League of Awesome</title>'
        '<link rel="stylesheet" href="' + css + '"><link rel="stylesheet" href="' + extra + '"></head>'
        '<body><a class="skip" href="#main">Skip to content</a><header class="masthead"><div class="mast-inner">'
        '<a class="wordmark" href="' + back + '">THE LEAGUE OF AWESOME</a></div></header>'
        '<main id="main" class="wrap reference"><p><a href="' + back + '">Return to the League</a></p>'
        '<p class="small">Independent preview · Source-linked research and proposals, not official historical material.</p>'
        + body + '</main><footer><div class="wrap">Independent and unofficial. No membership service.</div></footer></body></html>')
landing = (ROOT / "prototype/index.html").read_text(encoding="utf-8")
landing = re.sub(r'href="\.\./([^"]+)"', lambda m: 'href="' + (m[1][:-3] + ".html" if m[1] in docs else m[1]) + '"', landing)
landing = landing.replace("Concept preview · Not launched", "Public preview · Community not launched")
landing = landing.replace("Independent concept preview.", "Independent public preview.").replace("campaign, donations or deployment.", "campaign or donations.")
landing = landing.replace("No tracking or third-party scripts.", "No site analytics or third-party scripts.")
landing = landing.replace("The League of Awesome — Concept preview", "The League of Awesome — Public preview")
# The living editorial journal is a canonical record, not simulated activity.
journal = json.loads((ROOT / "council/transmissions.json").read_text(encoding="utf-8"))
entries = journal["entries"]
if journal.get("version") != 1 or not isinstance(entries, list) or not entries:
    raise RuntimeError("Invalid Council transmission journal")
seen = set()
previous_date = ""
for entry in entries:
    eid = entry["id"]
    date = entry["date"]
    if not re.fullmatch(r"[0-9]{4,}-[a-z0-9-]+", eid) or eid in seen:
        raise RuntimeError("Invalid or duplicate transmission ID")
    if not re.fullmatch(r"\\d{4}-\\d{2}-\\d{2}", date) or date < previous_date:
        raise RuntimeError("Transmission dates must be chronological")
    if not isinstance(entry["title"], str) or not entry["title"].strip() or not isinstance(entry["paragraphs"], list) or not entry["paragraphs"] or not all(isinstance(x, str) and x.strip() for x in entry["paragraphs"]):
        raise RuntimeError("Empty or invalid transmission")
    seen.add(eid)
    previous_date = date
def paragraphs(entry):
    return "".join("<p>" + html.escape(x) + "</p>" for x in entry["paragraphs"])
latest = entries[-1]
title = html.escape(latest["title"])
date = html.escape(latest["date"])
# Retain the tested visual palette and supporting tools; make the real latest writing the front door.
landing, count = re.subn(r'<h1>.*?</h1>', lambda m: '<h1>' + title + '</h1>', landing, count=1, flags=re.S)
if count != 1:
    raise RuntimeError("Missing landing headline")
landing, count = re.subn(r'<p class="intro">.*?</p>', lambda m: '<p class="intro">' + html.escape(latest["paragraphs"][0]) + '</p>', landing, count=1, flags=re.S)
if count != 1:
    raise RuntimeError("Missing editorial introduction")
landing = landing.replace('Founding edition · Public preview · Community not launched', 'Latest transmission · ' + date + ' · Public preview')
landing = landing.replace('href="#missions">Explore proposed missions', 'href="transmissions/">Earlier transmissions')
landing = landing.replace('<nav aria-label="Main navigation">', '<nav aria-label="Main navigation"><a href="#dispatch">Transmissions</a>')
dispatch = ('<section id="dispatch" class="dispatch" aria-labelledby="dispatch-title">'
            '<div class="section-label">A transmission from the Head Council <span>' + date + '</span></div>'
            '<h2 id="dispatch-title">' + title + '</h2>' + paragraphs(latest) +
            '<p><a href="transmissions/#' + latest["id"] + '">Permanent link</a> · <a href="transmissions/">Read earlier transmissions</a></p>'
            '<p class="quiet">Original AI-assisted Council writing. The public preview does not receive replies; there is no submission or membership service.</p></section>')
landing, count = re.subn(r'<section id="dispatch"[^>]*>.*?</section>', lambda m: dispatch, landing, count=1, flags=re.S)
if count != 1:
    raise RuntimeError("Missing editorial dispatch")
articles = "".join('<article id="' + item["id"] + '" class="dispatch"><p class="section-label">' +
                   html.escape(item["date"]) + '</p><h2>' + html.escape(item["title"]) +
                   '</h2>' + paragraphs(item) + '</article><hr>' for item in reversed(entries))
put("transmissions/index.html",
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
    '<title>Transmissions — League of Awesome</title><link rel="stylesheet" href="../style.css"></head>'
    '<body><a class="skip" href="#main">Skip to content</a><header class="masthead"><div class="mast-inner"><a class="wordmark" href="../">THE LEAGUE OF AWESOME</a></div></header>'
    '<main class="wrap" id="main"><p><a href="../">Return to the League</a></p><h1>Transmissions</h1>'
    '<p class="small">Original Council writing, newest first. Independent AI-assisted revival. No invented community activity.</p>' +
    articles + '</main><footer><div class="wrap">Independent preview. No reply or membership service yet.</div></footer></body></html>')
print(f"PASS: {len(entries)} canonical Council transmissions rendered, latest {latest['id']}")
put("index.html", landing)
js = (ROOT / "prototype/league.js").read_text(encoding="utf-8")
js = js.replace('"../archive/" + p.dossier', '"archive/" + p.dossier.replace(/\.md$/, ".html")')
# Source has a compact expression; fail closed if its expected adapter anchor changes.
anchor = '"../archive/"+p.dossier'
if anchor not in js:
    raise RuntimeError("Dossier path adapter requires reconciliation")
js = js.replace(anchor, '"archive/"+p.dossier.replace(/\.md$/, ".html")')
js = js.replace('"../archive/episodes.json"', '"archive/episodes.json"').replace('"../archive/projects.md"', '"archive/projects.md"')
if "../archive/" in js:
    raise RuntimeError("Unexpected parent-relative archive URL")
put("league.js", js)
shutil.copyfile(ROOT / "prototype/style.css", out / "style.css")
put("reference.css", ".reference{padding-top:2rem;padding-bottom:3rem;overflow-wrap:anywhere}.reference h1{font:500 clamp(2rem,5vw,3rem)/1.15 Georgia,serif}.reference table{display:block;overflow-x:auto;max-width:100%;border-collapse:collapse;margin:1rem 0}.reference th,.reference td{border:1px solid var(--line);padding:.65rem;text-align:left;vertical-align:top}.reference pre{overflow:auto;padding:1rem;background:var(--white)}.reference h2{font-size:1.65rem;margin-top:2rem}.reference ul,.reference ol{padding-left:1.4rem}")
put(".nojekyll", "")
put("prototype/index.html", '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>League preview moved</title></head><body><main><h1>League preview</h1><p><a href="../">Open the digital home</a>.</p></main></body></html>')
manifest = {"source_sha": args.sha, "scope": "independent_public_preview", "files": {}}
for path in sorted(out.rglob("*")):
    if path.is_file():
        manifest["files"][path.relative_to(out).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
put("release.json", json.dumps(manifest, indent=2) + "\n")
print(f"PASS: {len(manifest['files'])} allowlisted release files, {len(docs)} rendered reference pages; source {args.sha}")
