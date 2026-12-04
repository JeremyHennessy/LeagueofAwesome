# Website outline — The League of Awesome / the ORG

2026-12-04 | Council-proposed information architecture and experience design. The owner endorsed the direction, not these exact labels or layouts. See [ORG product blueprint](ORG_MASTER_PLAN.md) for implementation and authorization gates. Preserve the verified current editorial release until the new experience passes testing.

## 1. Navigation

Public primary nav: Home · The Council · Interesting News · Explore the ORG · The Playground. My Space appears as the primary personal action; Archives and Field Guide remain visible in secondary navigation. Do not expose dead controls as working features. Before member launch, Explore/My Space lead to a transparent design preview or local studio; clearly label unavailable community functions rather than fabricate activity.

Signed-in future shell: same public navigation, My Space, private conversations, settings. A quiet invitation inbox, not a stream of attention notifications. No notification counts unless actual unread items. The owner controls notification preferences. Global search for opt-in people/interests, projects, news and historical sources, with distinct result categories.

## 2. Home — a world worth exploring

Desktop conceptual wireframe (not final visual approval):

    THE LEAGUE OF AWESOME    Council   News   Explore   Playground    My Space
    ────────────────────────────────────────────────────────────────────────
    Latest transmission                  The World Is Still Interesting
    Large editorial headline             One featured discovery
    Opening thought, original text       Science / nature / human ingenuity
    Read / older transmissions           Short sourced stories
    ────────────────────────────────────────────────────────────────────────
    Explore the ORG                       Things being made
    A few consented personal pages        Real member projects or editorial ideas
    Browse by curiosities / talents       No synthetic member activity
    ────────────────────────────────────────────────────────────────────────
    The Field Guide • Archives • About / Independence • Privacy / Help

Lead with actual new writing, not a mission dashboard. Feature selections have editorial reasons, not popularity. No fake people or empty engagement metrics; before community launch, use a clear invitation to explore the vision/design studio in place of members. A finite collection; links and pagination instead of infinite feed. Mobile stacks the transmission, news and discovery paths in that order; navigation wraps or uses a keyboard-accessible menu. Preserve approved typography/layout where applicable; actual personal theme layout may differ within a consistent outer shell.

## 3. Proposed route map

Paths below are product targets relative to the GitHub Pages project root; existing pages continue to work. Use static route generation for public editorial pages; future dynamic member routes are served by the authorized application/router and must work on direct links. Preserve permanent links and redirects if routes evolve.

| Route | Experience | Status at baseline |
|---|---|---|
| / | Editorial home | Public preview verified |
| /transmissions/ and stable anchors | Council journal, earlier thoughts and new lore | Public preview verified |
| /news/ and stable anchors | The World Is Still Interesting, categories, date, source, commentary, corrections | Public preview verified |
| /org/ | Explore personal worlds, opt-in directory and discovery | Proposed |
| /org/people/ | Interest, skill, curiosity and collaboration search | Proposed; real member service needed |
| /org/p/:slug | A person's distinctive page, reader mode, guestbook if enabled | Proposed; real member service needed |
| /my-space/ | Local studio first, then authenticated private page editor and publication controls | Proposed |
| /my-space/preview/ | Desktop/mobile and public-visitor preview, validated import/export | Proposed |
| /playground/ | Ideas, creative prompts, ongoing projects and finished creations | Proposed; existing local tools retained |
| /playground/power-moves/ | Expressive gestures, unusual talents and things people can share | Proposed expansion of existing workshop |
| /playground/braincrack/ | Rough ideas, questions and permissioned collaborations | Proposed expansion of existing desk |
| /playground/projects/:slug | Project-owned page, voluntary collaborators, posts and outcomes | Proposed |
| /quack-packs/ and /quack-packs/:slug | Public eligible groups or private invited groups | Proposed |
| /council/ | Council character, transmissions, private conversation when authorized | Partial: public editorial records only |
| /archives/ | Searchable episode index, project atlas, original culture and source references | Existing home archive section; route proposed |
| /field-guide/ | Discover traditions, shared language and current lore | Existing reference material; route proposed |
| /settings/ | Account, access, privacy, export, deletion, blocked users, notifications | Proposed; member service gate |
| /help/ | Independence, moderation/reporting/appeal, rights, accessible reader mode | Proposed expansion of current documentation |

## 4. Personal world — a real personal website

Each person decides what to show. A profile is not a mandatory CV. Example composition for a labelled design fixture, not a real member:

    [League nav and accessibility controls — consistent neutral shell]
    ╔═════════════ PERSONAL PAGE / chosen title & background ═════════════╗
    ║  Name or pseudonym               optional self-chosen avatar       ║
    ║  A self-written hello, or a poem, or a single image                 ║
    ╠═══════════════════════╦═════════════════════════════════════════════╣
    ║  Things I know        ║  What I am fascinated by right now         ║
    ║  Power Moves          ║  Journal / artwork / tiny inventions      ║
    ║  A few useful links   ║  Braincrack: ideas that are not ready      ║
    ║  My little internet   ║  Cabinet of Curiosities                    ║
    ║  Quack Packs          ║  Looking for: optional collaboration      ║
    ╠═══════════════════════╩═════════════════════════════════════════════╣
    ║  Guestbook (only if enabled)    [Offer connection if opted in]     ║
    ╚═════════════════════════════════════════════════════════════════════╝

This is one possible arrangement. A gallery can be full-width; a retro page can use columns; a quiet personal note can be a single text block. No need for the same modules, colors, avatar shape or aesthetic. No public popularity count. Reader view must retain the content without decorative styles; focus, contrast, mobile overflow and accessible media controls are tested.

### My Space editor

A three-part layout: add/rearrange modules, editable page canvas, style palette. Provide a mobile/desktop preview toggle and plain reader preview. Start from blank or distinct themes. Edit module content inline or in an accessible editor; reorder by keyboard as well as pointer; optional advanced safe controls. Preview, undo/reset, export/import; published profile revisions only after explicit publish. Local studio stores no server data, no hidden browser persistence unless clearly opted in; export is an explicit user action. Imported design content is sanitized and validated, does not execute. Initial route must say it is a private local prototype, not a membership form. Future account editor uses explicit visibility, preview as visitor and ownership controls.

## 5. News — The World Is Still Interesting

Headline and small feature; category links or accessible filters (All, Science, Nature, Space/Technology, Human Ingenuity, Good News, Weird, Arts). Cards show original title, short editorial explanation, source/date and optional Council observation. Open a story page/anchor with source link and correction history. Offer older editions and bounded pagination; no infinite scrolling. Only rights-cleared media. A private member suggestion path comes after consent/moderation service. No false claim of live news; show real curation date. No pressure to take action on a story.

## 6. Explore the ORG — serendipity, with agency

A public reader can browse opted-in pages by interests, Power Moves, learning goals, projects and collaboration offers. Small curated web rings and optional surprise discovery among eligible public pages; no use of hidden data and no popularity ranking. Search results explain what matched, show the person's chosen identity and excerpt, link to their own page. People may opt out of search or introductions. Before launch, show the actual status and local studio, not a fake directory.

Future user flow: discover interest -> visit a personal page -> read about their work -> bookmark a link or request an opt-in introduction -> wait for acceptance -> optionally talk or collaborate. Respect declines, blocking, moderation and quiet departure. Give people control over visibility and reach.

## 7. Council, Playground and groups

Council page: newest original transmission, chronological journal, related previous thoughts, source-linked history and new lore. Optional "Talk to the Council" launches the authorized real private AI conversation (not present initially). It explains processing/retention, offers optional memory and export/delete, and asks separate permission before proposing an excerpt for public use. Disclose AI identity. No fictional replies attributed to real Sports Racers.

The Playground is a collection of actual ideas and works, not compulsory missions. Show open questions, unfinished experiments, shared creations and voluntary invitations with distinct status. Project pages can be as simple as a title, description, artifacts and named willing contributors; optional collaboration requests and updates. Close or archive whenever appropriate. Power Moves and Braincrack are expressive traditions, not just form generators. Keep existing local tools reachable but secondary.

Quack Packs: a group's own page, its chosen theme and links, membership by invitation or request, owner-set visibility and voluntary exit, real participants only. No default public roster for private groups. Future group conversation and collaboration gated by access control and moderation; not an initial open chatroom.

## 8. Core journeys

1. Anonymous discovery: home -> a transmission or news item -> source/related story -> optional archive or public personal page. No account wall.
2. Design before joining: home -> My Space studio -> choose blank or starter -> add/reorder modules -> change style -> preview -> export/import. No submission.
3. First real member (pilot only): consent and pseudonym -> private draft -> visibility/rights preview -> explicit publish -> share link -> optional discoverability.
4. Connection: discover page -> understand why it matched -> opt-in invitation -> accept/decline -> permitted conversation or project. No forced escalation.
5. Shared creative work: a real idea -> willing people -> shared project/page or independent links -> artifact and reflection if desired. No mandatory approval workflow for harmless personal creativity.
6. Council participation: private conversation -> optional explicit publication proposal -> review and attribution choice -> real published response or no publication. Deletion and corrections visible as appropriate.
7. Leaving: remove page from discovery, block/leave group, export, unpublish or delete account and private memory. Explain retained public copies and service retention.

## 9. Responsive, accessible, safe visual design

The public shell can preserve the existing green/cream editorial palette while evolving through owner review. Personal worlds deliberately vary. Use original assets and design, not replicas of MySpace/LinkedIn logos or protected site graphics. Contemporary typography and accessibility under the retro spirit: semantic headings, visible focus, keyboard access, text alternatives, reduced motion, readable foreground/background combinations, no autoplay and no layout that forces horizontal scrolling on ordinary mobile. Provide safe fallback for broken external media and ensure rich custom themes cannot obscure reporting, navigation or privacy controls.

The information architecture is a proposal; preserve verified features and do not count route names as functionality. Next concrete implementation is the reversible local personal-page studio and genuinely distinct layouts, in parallel with actual Council writing and sourced news.
