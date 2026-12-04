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

## 2026-12-04 — actual landing viewport visual inspection
- Source: artifact 15866996543, [run 47385033594](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47385033594), tested commit c15dbe16deea6bd6034fb105343511b51fa1e2ac. Downloaded ZIP (201564 bytes), extracted and opened all three actual PNGs. The image dimensions and SHA-256 digests below were computed from the extracted bytes.
- The current archival commit 2f9373fc916ee01f8ec64ca7a128f5d584865cd3 has byte-identical prototype HTML/CSS/JS (verified Git blob SHAs: index.html 9ce4afd9023bd446623e6eca2864b8a14465f97b; style.css d1b74dcf0fb1599a64e92642044f38119456e760; league.js 35a9bdcd4ae806b2eef22b79a9c7deb105fc5b39). The archive data changed; do not extend this visual evidence to dynamic archive cards.
| Screenshot | Dimensions | SHA-256 |
|---|---|---|
| desktop-1440x900.png | 1440 × 900 | c9830c54a18f74ab59ad56be8f98da1c1532dc852f15160242052f107549fb05 |
| mobile-390x844.png | 390 × 844 | 463c0c76b5fff25c7d637732de46450af2e06e871a0d5a210eb344b66af06855 |
| mobile-320x844.png | 320 × 844 | c042f7862d9ce43b1fe68ce35f0c90a24baf72ae1cbeced2a0d49060660e346a |

Observed: desktop nav, hero headline, introductory text, both calls to action and independence disclosure are visible and do not overlap. At 390 px, navigation wraps, headline remains readable, calls to action stack and independence disclosure is visible. At 320 px, navigation wraps to two rows, the headline wraps to three lines, both calls to action fit, and disclosure continues below the initial fold. No obvious overlap or horizontal clipping in these three initial viewports. No design changes made.

Scope: initial viewport only; no scrolled screenshots of missions, workshop, archive, or Council records; no measured contrast audit, assistive-technology review, actual handset test or owner visual approval. Existing width/keyboard CI is separate. Artifact has a seven-day retention policy; record hashes and origin, not a permanent artifact guarantee. Next collect scrolled section screenshots and test contrast/assistive technology before release review.

## 2026-12-04 — batch 017 CI
- Tested commit 2f9373fc916ee01f8ec64ca7a128f5d584865cd3; [run 47385842993](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47385842993), job 145225839679. Actual logs inspected, run/job success.
- Structural validation passed at 17:20:12Z: 249 indexed, 207 transcript-like and one script-like review, 80 wiki URLs. 16/16 browser groups passed at 17:21:02Z.
- Artifact 15868225768 (201564 bytes) uploaded; this artifact's contents not inspected. Prior viewport evidence from 47385033594 remains separately documented. Not full accessibility or production readiness.

## 2026-12-04 — first verified GitHub Pages preview
- Tested and deployed 4cd47370f95d368de52baf6a9e6de2ea43a766c4; [run 47388206044](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47388206044), build job 145234168711 and deploy job 145234576156. Both success; logs inspected.
- Canonical validator: 249 indexed, 219 transcript-like and one script-like reviewed, 80 exact wiki URLs. Curated package: 42 allowlisted release files, 33 rendered references. Packaged app tested at project subpath; 17/17 browser groups passed 17:33:42Z, including local reference/dossier links and all existing privacy, interaction and responsive checks.
- Scrolled viewport artifact 15868404404 (1471649 bytes) uploaded, not inspected yet. Pages artifact 15868877530 uploaded.
- 17:34:03Z live check confirmed public root and seven exact release asset hashes for source 4cd47370f95d368de52baf6a9e6de2ea43a766c4, at https://jeremyhennessy.github.io/LeagueofAwesome/. This establishes first live static preview, not full live browser interactions, accessibility certification, owner design approval or membership service. New release must be verified separately.

## 2026-12-04 — batch 019 verified live
- Source ea693f02a1bb580cb2705f370f1fbbb782c06673; [run 47388937778](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47388937778), build 145236751161, deploy 145237306255. Both success; logs inspected.
- 249 indexed, 231 transcript-like + one script-like review, 80 wiki URLs. 45 allowlisted files, 36 rendered references. 17/17 packaged browser groups passed 17:37:59Z.
- Artifact 15870115198 (1467540 bytes) uploaded; contents not yet inspected. At 17:38:30Z public root and seven exact release asset hashes verified at https://jeremyhennessy.github.io/LeagueofAwesome/. Separate web open inaccessible; not full live browser/accessibility review.

## 2026-12-04 — complete pinned text corpus live and scrolled visual review
- Source eb07def8e17ee0081a82a95cd14ec45663049715; [run 47390721061](https://github.com/JeremyHennessy/LeagueofAwesome/actions/runs/47390721061), build 145243019610 and deploy 145243425093 success; actual logs inspected.
- 249 indexed, 248 transcript-like + one script-like reviewed, 80 exact wiki URLs. 48 allowlisted files, 39 rendered references; 17 browser check groups passed at 17:47:40Z. At 17:48:06Z public root and seven exact release asset hashes passed. Viewport artifact 15868424655 uploaded.
- Separately downloaded the immediately preceding Pages screenshot ZIP, artifact 15870115198 (1467540 bytes), from 47388937778. Extracted and visually inspected three contact sheets of all 21 actual PNGs (initial + six sections at 1440x900, 390x844, 320x844). No obvious overlap/clipping in captured regions. Narrow screens show sections and long forms across successive viewports; not a complete full-page or screen-reader inspection. The first two mission cards lacked direct planning paths, unlike M003. D017 adds those paths without CSS changes. This visual observation is for ea693f0, not the new feature. Subsequent screenshots and tests required.
- Public browser smoke added to deploy workflow, after release hashes and with a second integrity check afterward; unobserved at authoring. Synthetic input only, no user submission or persistent storage.

## 2026-12-04 — corrected public smoke verified
Source 3b489fa4c9e7ba2012f28156e3991b8d84e841b1; run 47391511845, build 145246190598 and deploy 145246813517 completed successfully; actual logs inspected. 48 files, 39 rendered references, 18 packaged browser groups passed at 17:53:07Z. Public root and seven exact assets verified 17:53:36Z and 17:54:37Z. Live mobile archive/search and two private mission starters passed 17:54:35Z, no extra draft requests or site storage. Direct web open unavailable; no new screenshot inspection or full accessibility audit. No membership service.

## 2026-12-04 — automated source palette release gate
Source 5aa15b3e0982729cc87d9bd9373c2c068c092bb5; run 47397745706 completed successfully, build 145267680844 and deploy 145268561643 logs inspected. 20 selected source palette pairs passed 18:26:45Z; 48 files/39 references, 18 packaged browser groups passed 18:27:50Z. Public root/seven asset hashes verified 18:28:23Z and 18:29:25Z; live mobile archive/search and two private mission starters passed 18:29:25Z with no extra draft requests/site storage. No full rendered accessibility or screen-reader audit. Subsequent archive/plan changes not yet verified live.

## 2026-12-04 — editorial journal and news publication
Source 8c212dd82a3b032058354a27b8be8a61dfbb2ad7, run 47417408387, build 145336689748 and deploy 145337273723 succeeded; inspected actual logs. At 20:20:19Z rendered three canonical transmissions and five dated source-linked news entries, 50 files/39 references; 20 packaged browser groups passed 20:20:25Z including exact news links and journal anchors. Public root/nine assets matched 20:20:43Z and 20:21:08Z; mobile archive and private mission smoke passed 20:21:08Z. No independent source-content check, actual live news interaction test, full accessibility audit or member service established by these logs.
