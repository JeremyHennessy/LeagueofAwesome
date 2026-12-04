# League digital home — internal concept prototype
Proposed implementation for D008; no owner-approved visual baseline, public launch, hosting configuration, membership, data collection, tracking, or external outreach.

From a local checkout of the repository root, run:

    python -m http.server 8000 --bind 127.0.0.1

Then open http://127.0.0.1:8000/prototype/ in a browser. Stop the server when done. The app fetches the canonical archive JSON and Markdown from the same local origin; do not open index.html directly via file://. No package installation or paid service needed. Do not deploy without authorization.

Features implemented: modern-first landing, original Council dispatch, three clearly marked proposed missions, private in-memory Power Move draft, Field Guide, searchable/filterable/paginated historical episodes and searchable project register, derived live-from-files coverage counts, source/dossier links and Council records. No functional ORG or public posting; no analytics, storage, login or backend.

## Verification
The generated JavaScript pure model functions were exercised against the actual archive at parent a22a7a7a5f5cca9bda2202a1c46f07602b1a606d in the authoring session. 12/12 checks passed: counts, reviewed, unreviewed, script, date, term, empty, projectCount, projectDossiers, projectSearch, draft, blankDraft. Canonical input: 249 episodes, 86 reviewed, 163 awaiting, 37 project entries, 6 linked dossiers. This establishes model logic against the current files, not a browser test. DOM rendering, HTTP serving, interaction, keyboard navigation, contrast, responsive screenshots and actual deployment have not yet been verified. The existing standalone Python archive validator was not executed. Next: run local browser tests, test source errors, keyboard and screen-reader behavior, compare desktop/mobile screenshots, and obtain owner review. Keep the archive as context, not the landing-page purpose.

No use of historical art, lyrics, recordings or third-party script libraries. Original icon and typography treatment are provisional design choices.

## Repeatable verification (increment 002)
Run `python scripts/validate_archive.py` in the repository checkout. Install Playwright 1.57.0 into a local virtual environment and its Chromium browser, then run `python scripts/check_prototype.py`; set CHROMIUM_EXECUTABLE to a compatible installed Chromium if appropriate. The test serves the real repository on a loopback address, checks actual canonical counts, search, filters, pagination, project cards, private drafts/no submission or storage, desktop/mobile overflow, keyboard skip navigation and the archive failure state. It blocks external browser requests. No service is published. The new GitHub Actions workflow requests standard hosted verification, not deployment; run results must be inspected before claiming a pass. Local Chromium exists in the authoring environment, but DNS blocked retrieval of the actual checkout, so local execution of the actual page remains unverified at authoring time.

## Increment 004 — private Braincrack experiment desk
The modern Unfinished Department proposal now has an actual no-account planning tool: idea, smallest safe test, time box, evidence criterion, limits/permission, review decision, and a copyable in-memory draft. Explicitly no mission activation, automated execution, assessment of safety, storage, tracking or submission. Existing Power Move workshop, visual stylesheet, archive search and navigation are preserved. Added two browser test groups for required input, mission navigation, draft contents, reset and request/storage isolation; CI must run before counting a pass. This is original contemporary functionality inspired by 080 and 093, not a historical challenge replica.

## Increment 005 — own your work
Power Move and Braincrack drafts can now be explicitly exported as UTF-8 plain-text files on the user's device after drafting. No auto-download, account, remote request, server submission, local/session storage or publication. Downloaded files are controlled by the user; clearing the form does not remove a previously exported file. Preserve manual copy as an alternative. Two browser tests exercise actual download filenames and exact content, check no additional HTTP requests or site storage, and verify disabled/reset behavior. CI result pending until observed. Existing stylesheet and archive flows unchanged. This is a small original implementation of the continuity lesson in P007/S035, not a reenactment or live ORG.

Increment 005 verification: [run 47377633700](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47377633700) passed all 14 browser groups on 884431b3467c20e703ee0f0db9258debf72c3fde, including both explicit exports. Full visual and accessibility review remains pending; see [verification evidence](../docs/VERIFICATION.md).

## Increment 006 — accessibility and visual evidence harness
The verification harness adds two browser groups: semantic landmark/label/status/fragment integrity and a keyboard-only Power Move workflow with a computed focus indicator. CI captures initial desktop (1440×900) and mobile (390×844, 320×844) viewport screenshots as a seven-day workflow artifact, with no submitted or personal data. Screenshots must actually be inspected before visual approval; generated screenshots are not an accessibility certification. No HTML, stylesheet, application logic or production deployment changed. CI is pending until observed.

## Visual evidence checkpoint
Actual initial desktop and mobile screenshots from run 47385033594 have been downloaded and inspected; landing layout appears coherent at 1440, 390 and 320 px widths. At 320 px the independence disclosure extends below the first fold. See docs/VERIFICATION.md for provenance, hashes and scope. This is a limited visual inspection, not an owner-approved baseline, comprehensive accessibility review or authorization to deploy.

## GitHub Pages public preview (D016)
The prototype remains the canonical local source. scripts/build_pages.py produces a curated root app plus rendered references in a separate output directory. .github/workflows/pages.yml tests the package at the repository project path, publishes only after build/test success and verifies the live release. See docs/PAGES_DELIVERY.md. No member service or actual mission launch; do not claim successful deployment until observed.
