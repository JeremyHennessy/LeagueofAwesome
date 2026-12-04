# Verification evidence

## 2026-12-04 — first successful standalone archive and browser CI

- Tested commit: 10c98ba90ece8515eb5524c8890e59503f7acdd7
- [GitHub Actions run 47373908864](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47373908864), job 145183810977.
- Run and job conclusions: success; actual job logs inspected.
- Structural validation log timestamp: 2026-12-04T16:15:40Z. 249 indexed records, 97 transcript-like reviews, 1 script-like review, 80 historical wiki URL strings.
- Browser checks finished at 2026-12-04T16:16:11Z: 10 of 10 groups passed on actual localhost-served checkout using Playwright Chromium.
- Groups: actual HTTP page and coverage; episode pagination; date and empty search; review filters; project search and complete register; private draft with no submission or browser storage; desktop width and no uncaught page errors; 390px and 320px responsive widths; keyboard skip link; explicit archive fetch failure.

Scope: the workflow checked repository data and application behavior, not historical authenticity, completeness, rights, a visual screenshot inspection, a comprehensive accessibility/security audit, owner design approval, deployed production, or real membership functionality. Direct comparison to the pinned upstream archive was performed separately in batch 008. The standalone CI validator was run without the optional upstream source argument. The subsequent contributor-compact revision changed only documentation; compared with the tested commit, archive, prototype, scripts, and workflow files were unchanged.

Local raw.githubusercontent.com DNS failure prevented local checkout tests; standard public-repository hosted CI succeeded instead. GitHub's job log also warned that checkout@v4 targets deprecated Node.js 20 and was forced to Node.js 24. It succeeded on this run; consider an independently verified dependency update in a later maintenance task, not an unrelated change to a working baseline. No site or service was deployed.

Repeat on each material archive/prototype change. A green result is only evidence for the actual tested commit and test scope; it is not permission to launch.

## 2026-12-04 — batch 009 and Braincrack increment 004

- Tested commit: e60eeca841402d1fa32f430020b2509e0f520dc9
- [Run 47375976189](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47375976189), job 145191045998. Run/job success and actual logs inspected.
- Structural validation passed at 16:26:40Z: 249 source records, 109 transcript-like and one script-like review, 80 historical wiki URLs. Pinned source comparison was performed separately during batch 009.
- Actual Chromium browser checks passed 12/12 groups at 16:27:09Z: the ten baseline groups plus private Braincrack mission navigation, required fields, draft content and no submission, and experiment reset/privacy.
- Private draft and experiment tests observed no added requests or local/session storage, not a comprehensive security certification. Desktop and mobile widths checked, not visual screenshot inspection or a full accessibility audit. Existing checkout action deprecation warning persists; no unnecessary dependency changes made. No site deployed and no active missions or members claimed.

## 2026-12-04 — batch 010 and private draft portability increment 005

- Tested commit: 884431b3467c20e703ee0f0db9258debf72c3fde. [Run 47377633700](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47377633700), job 145196835838. Run/job success and actual logs inspected.
- Standalone structural validation succeeded at 16:35:25Z: 249 indexed records, 121 transcript-like reviews, one script-like review and 80 historical wiki URLs. Direct pinned-source comparison was performed separately in batch 010.
- Actual Chromium browser checks passed 14/14 groups at 16:35:51Z. Prior 12 groups passed; two new groups verified explicit user-initiated Power Move and Braincrack file exports, exact filenames/content, no additional HTTP requests or local/session storage by the site. Reset/disabled state also tested. Exported files are user-controlled, not publication or service persistence.
- Responsive width and keyboard skip-link checks passed; no complete visual screenshot inspection, accessibility/security audit or public deployment. The checkout action Node.js deprecation warning remains, without failure. Rerun after material changes. Documentation-only evidence revision does not alter tested application or archive files.

## 2026-12-04 — increment 006 semantic and keyboard checks
- Tested commit 597ae16ea673bc05ce460151f1cfca26fe24863f; [run 47381224246](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47381224246), job 145209570844. Run/job success; actual logs inspected.
- 16/16 browser groups passed at 16:55:15Z. Structural validator: 249 indexed, 147 transcript-like, one script-like review, 80 wiki URLs. Added semantic landmarks/labels/status/fragment checks and keyboard-only Power Move draft with computed focus style.
- Artifact 15863719867, league-preview-viewport-evidence, 201564 bytes, upload succeeded. Initial viewport images configured at desktop 1440x900 and mobile 390x844/320x844; image contents not inspected. No visual approval, full accessibility or security certification, public deployment or actual membership implied.

## 2026-12-04 — batch 013 CI
- Tested commit 52520713bf6c4c089911dd9a67dca90ff460b014; [run 47381963530](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47381963530), job 145212192523. Actual logs inspected, run/job success.
- Structural validation passed at 16:59:06Z, 249 indexed, 159 transcript-like and one script-like review, 80 wiki URLs. 16/16 browser groups passed at 16:59:54Z.
- Artifact 15864971735, 201564 bytes, successfully uploaded. Visual contents not inspected. This does not establish full accessibility, security or release readiness.

## 2026-12-04 — batch 014 CI
- Tested commit 70844a9a0f8926e5628dd35b6b6a495cb67a5ba2; [run 47382913745](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47382913745), job 145215493217. Actual logs inspected, run/job success.
- Structural validation passed at 17:04:14Z: 249 indexed, 171 transcript-like and one script-like review, 80 wiki URLs. 16/16 browser groups passed at 17:05:04Z.
- Artifact 15863639211, 201564 bytes, uploaded successfully; image contents not inspected. Not full accessibility, security or production readiness.

## 2026-12-04 — batch 015 CI
- Tested commit 41886fce76b15bcf52983639ea78ecc8f28062aa; [run 47383739897](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47383739897), job 145218418613. Actual logs inspected, run/job success.
- Structural validation passed at 17:08:45Z: 249 indexed, 183 transcript-like and one script-like review, 80 wiki URLs. 16/16 browser groups passed at 17:09:29Z.
- Artifact 15865605927 (201564 bytes) uploaded; images not inspected. Not full accessibility/security or production readiness.

## 2026-12-04 — batch 016 CI
- Tested commit c15dbe16deea6bd6034fb105343511b51fa1e2ac; [run 47385033594](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47385033594), job 145222982058. Actual logs inspected, run/job success.
- Structural validation passed at 17:15:44Z: 249 indexed, 195 transcript-like and one script-like review, 80 wiki URLs. 16/16 browser groups passed at 17:16:43Z.
- Artifact 15866996543 (201564 bytes) uploaded; images not inspected. Not full accessibility/security or production readiness.
