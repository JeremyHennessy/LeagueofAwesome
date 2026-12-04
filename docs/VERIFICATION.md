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
