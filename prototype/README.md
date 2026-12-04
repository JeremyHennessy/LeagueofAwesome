# League digital home — internal concept prototype
Proposed implementation for D008; no owner-approved visual baseline, public launch, hosting configuration, membership, data collection, tracking, or external outreach.

From a local checkout of the repository root, run:

    python -m http.server 8000 --bind 127.0.0.1

Then open http://127.0.0.1:8000/prototype/ in a browser. Stop the server when done. The app fetches the canonical archive JSON and Markdown from the same local origin; do not open index.html directly via file://. No package installation or paid service needed. Do not deploy without authorization.

Features implemented: modern-first landing, original Council dispatch, three clearly marked proposed missions, private in-memory Power Move draft, Field Guide, searchable/filterable/paginated historical episodes and searchable project register, derived live-from-files coverage counts, source/dossier links and Council records. No functional ORG or public posting; no analytics, storage, login or backend.

## Verification
The generated JavaScript pure model functions were exercised against the actual archive at parent a22a7a7a5f5cca9bda2202a1c46f07602b1a606d in the authoring session. 12/12 checks passed: counts, reviewed, unreviewed, script, date, term, empty, projectCount, projectDossiers, projectSearch, draft, blankDraft. Canonical input: 249 episodes, 86 reviewed, 163 awaiting, 37 project entries, 6 linked dossiers. This establishes model logic against the current files, not a browser test. DOM rendering, HTTP serving, interaction, keyboard navigation, contrast, responsive screenshots and actual deployment have not yet been verified. The existing standalone Python archive validator was not executed. Next: run local browser tests, test source errors, keyboard and screen-reader behavior, compare desktop/mobile screenshots, and obtain owner review. Keep the archive as context, not the landing-page purpose.

No use of historical art, lyrics, recordings or third-party script libraries. Original icon and typography treatment are provisional design choices.
