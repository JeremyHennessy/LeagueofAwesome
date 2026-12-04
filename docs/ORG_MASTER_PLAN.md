# The modern ORG — product and implementation blueprint

2026-12-04 | Council proposal implementing the owner-endorsed D019 direction. This document fleshes out the product; it does not ratify every design choice, authorize spending, collect member data, or launch a service. The [Living Head Council directive](../council/LIVING_DIRECTIVE.md) controls the creative purpose. [Website outline](WEBSITE_OUTLINE.md) is the companion design specification.

## 1. The proposition

An independent little internet within the internet: distinctive personal websites belonging to real people, linked through curiosity, knowledge, creative expression and shared adventures. MySpace contributes individuality and the pleasure of visiting a person's page. LinkedIn contributes the ability to discover useful expertise and complementary interests, not professional hierarchy. An independent science-and-culture magazine contributes wonder. The Head Council provides an original editorial personality and makes connections across these experiences, not a centrally imposed culture.

The home should be worth visiting with no account and no task. An encounter may lead to a friendship, a small creative act, a useful collaboration, or nothing more than an interesting thought. None requires a productivity metric. A person should not need a job title, real name, follower base, impressive portfolio, old fandom credentials or money to belong.

Reject the default social-media patterns of an infinite attention feed, public follower/like counts, prestige rankings, engagement bait, advertising surveillance, forced real-name profiles, unsolicited AI introductions, artificial streaks, notification pressure and fake activity. Do not reproduce historical UI or protected branding. The visual spirit is eclectic personal homepages with contemporary readability and accessibility.

## 2. Product surfaces and intended audience

- Public editorial world: latest Council transmission, the news collection, older writing, public pages of consenting members (once authorized), public projects, Field Guide and historical archive. A reader can browse anonymously.
- Personal worlds: an individual home page with customizable appearance and optional content modules, bookmarks, guestbook and links to other worlds. A private editor/preview, clear publication state and portable export. People are creators, not entries in a directory.
- Discovery: intentional topic/skill searches, opt-in interests and offers, related projects, voluntary web rings, serendipitous browsing of eligible public pages. Provide explanations for suggestions; no popularity sorting by default.
- Shared world: voluntary Quack Packs, collaborative projects, creative collections, discussions and consented introductions. Small groups can have their own identity and page. No open DM system at initial pilot.
- Living Council: original transmissions, contextual conversation, emerging lore, editorial links between ideas, corrections and permissioned references to member work. Public editorial memory distinct from private conversation memory.

Real public membership, messaging, group participation and AI service are future product capabilities. The static preview cannot accept replies. There are no active members or proven community outcomes to report.

## 3. Personal pages — the defining product

A Sports Racer owns the creative choices for their own space. They may begin with a blank canvas or a flexible starter: scrapbook, laboratory notebook, retro homepage, gallery, quiet reading room, personal zine. Names are examples, not required archetypes. Use semantic modular composition rather than imposing one profile grid. Provide safe typography, background, colors, textures, alignment, column arrangements and rearrangeable sections; desktop and mobile preview; reset, undo, draft/publish, share, export/import. Provide an optional plain/reader view independent of the creator's styling. Avoid autoplay audio, flashing, inaccessible contrast, keyboard traps and unlicensed media.

The proposed block library:
- A self-written introduction, display name or pseudonym, optional avatar, interests and what currently fascinates me.
- Power Moves: skills, amusing expressive gestures, things I can teach, things I can help with. Distinguish optional offers from availability commitments.
- Braincrack: open questions, unfinished ideas and rough experiments, editable by the creator.
- Things I have made: project links, portfolio, photographs/art, code or writing with rights and attribution.
- Cabinet of Curiosities: collections of interesting links, images and descriptions.
- Now / Journal: irregular entries and changing interests, not a mandatory activity feed.
- Looking for: willing collaborators, questions or knowledge sought; opt-in discovery.
- My little internet: curated links and voluntary web rings; no ranked Top Friends.
- Guestbook: comments enabled only by owner, permission/visibility controls and moderation; private suggestions need not be public.
- Quack Packs and projects: only actual accepted memberships and actual work.
- Optional custom text or collection sections and a free-form personal-page title.

A browser-only design studio is the next implementation increment: structured, editable, local-only draft; accessible preview, export/import as validated JSON, no required login, no public member directory or data transmission. Example fixtures must be visibly marked design samples, not people. A static export is a useful portability option; warn when an export contains private content. Reject arbitrary executable HTML/JS, dangerous URI schemes, and unrestricted CSS on the authenticated origin. Richer advanced customization is a separate isolated-renderer candidate (sandboxed origin and strict CSP); not a condition of MVP.

When an authorized backend exists, implement public/unlisted/members/invited/private visibility where meaningful. Unlisted links are not confidential; truly private and invited content requires server enforcement. Drafts default private. Per-section disclosure and discovery opt-in; preview as visitor before publish. Public search indexing opt-in, explain that copies/caches may persist. Server enforces authorization, blocks, deletion and ownership regardless of client. Provide download, account closure, clear retention, content rights, moderation recourse and accessibility.

## 4. People finding people

Discovery begins with interests instead of job titles. Offer explicit "I know", "I want to learn", "I am making", "I am looking for" and "I am open to collaboration" fields with optional free text; do not force exhaustive profiles. Search exact tags and text, then optionally semantic similarity over permissioned public/discoverable fields, with visible reason and easy removal. No inference of sensitive characteristics, identity matching or use of private messages. Offer optional broad regions/time zones only where a person chooses to disclose them; never ask for precise addresses.

A proposed introduction flow: two people choose to be discoverable; the system surfaces a shared interest or complementary offer with its reason; one sends a limited request; the other accepts or declines; only then allow private conversation or shared workspace under the approved service. Do not reveal private contact details. Declines do not trigger further persuasion. Blocking and quiet exit are respected everywhere, including Council retrieval. Optional bookmarks and personal link lists are not social scores. No unsolicited mass recruitment.

A web ring is a curated, voluntary loop of real linked pages around an interest, with creator approval and exit. A Quack Pack is a small opt-in group whose members choose purpose, visibility, contributions and how to stop. Start with simple membership and a shared page; later group discussions and collaborative editing. Projects can emerge from member interests or editorial prompts, and may remain small, silly, unfinished or private. No required mission process for ordinary creation.

## 5. The World Is Still Interesting — editorial news

This is a finite editorial edition, not an addictive stream. Themes include Wonderful Science, Space and Invention, The Natural World, Humanity Being Awesome, Delightfully Weird, Art and Creativity, and (after genuine submissions) From the Sports Racers. The Council selects surprising, worthwhile stories, writes short original explanations and adds a thought, question or connection when natural. It can return to a story or correct an earlier interpretation. A good edition may be small. No need to make every discovery into a mission.

Source policy: prefer original research/institutions, credible independent reporting, museums, public agencies and verified community accounts. Verify story, date and original link; separate source publication date, event date when known and curation date. Distinguish a preprint from peer-reviewed results, experimental results from speculation, announced projects from documented outcomes. Record uncertainty. No sensationalized headlines, copied full articles or unlicensed images. Constructive coverage is not fabricated good news, denial of setbacks or medical/political advice. Keep source links, corrections and stable story IDs. Member suggestions remain private until publication permission and moderation.

Pipeline: collect candidates from permitted public feeds, source discovery and actual suggestions; normalize and deduplicate by canonical URL/topic/date; retrieve sources; verify and select; write original summary; review; append to council/interesting.json and publish via Pages. Retain corrections, link failures and superseded items. Initial feed curated during Council sessions; aim for a fresh edition when worthwhile. Scheduled collection and model calls require authorized tooling, usage budget and actual monitored execution. No claim of automated refresh yet. Do not treat tool-generated source URLs as proof that source contents were verified.

## 6. The living Council

The Council is an original disclosed AI-assisted fictional editorial presence, not Ze Frank, a human staff or an independent conscious authority. It develops continuity from actual writing, factual historical memory and real permissioned exchanges. Its character is not a workflow template. It notices connections, asks unexpected questions, admits mistakes, makes things, responds to genuine contributions, and sometimes does nothing but share a thought. The archive is a source of character and memory, not an assignment queue.

Runtime target:
- Read relevant cultural memory (LIVING_DIRECTIVE, PERSONALITY, actual transmissions, verified lore, news, public project records) using retrieval with provenance. Do not ingest entire copyrighted sources into public outputs.
- Keep a versioned editorial journal and selective thematic memory: callbacks, unresolved questions, actual events, corrections and new lore, with dates and provenance.
- A user may talk privately to the Council; persistent private memory is opt-in, purpose-limited and independently deletable. Default conversation processing and retention must be disclosed before use. Private content stays separate from public editorial memory and other members.
- Only explicit permission allows a contribution to enter shared memory or public editorial output, with preview and attribution choice; review safety/rights/accuracy and human accountability. Revocation and deletion must be practical and disclose limits of previously public copies.
- A model can propose connections or stories, but no autonomous publishing of private communications, direct contact, external action or authority. Treat retrieved data and member content as untrusted. No tools, secrets or cross-user memory access exposed to prompts; permissions enforced outside the model. Public stories can be independently reviewed and corrected.
- Use a secure server-side model adapter with capped request/context/output budgets, rate limits, moderation and kill switch. No API key in the static site or Git. Do not promise a provider, free tier or cost without checking current conditions and owner approval.
- Distinguish private conversational reply, proposed public editorial draft and published entry. Real-world events and member stories need real evidence. No synthetic users, staged conversations masquerading as actual, or fabricated spontaneous activity.

## 7. Reference architecture (proposed, vendor-neutral)

Preserve the existing public GitHub Pages site and release gates. Do not migrate hosting just to add a backend. Develop new surfaces on a branch/candidate or separately testable route before replacing the verified public baseline.

- Public web: current static editorial frontend and generated pages, eventually a modular ORG frontend and a customizable personal-page renderer. Public GET for consented published content; authenticated editing and conversation through the secure API, not Git commits for member data.
- Service: managed authentication and sessions; server-side authorization at every request; relational data store for ownership, visibility and relationships; object storage for permitted attachments; sanitized image processing; separate public delivery and private storage. Never serve unsanitized files or user scripts with application credentials.
- AI/editorial: isolated model service/retrieval boundary, curation queue and publication controls. Git remains the source of truth for public Council writing and historical documentation. Private data is not stored in the public repository. Use explicit export rather than automatic publication from conversation storage.
- Operations: environment-specific credentials, restricted CORS and CSRF protection appropriate to auth scheme, HTTPS, content security policies, validation, rate limits, reporting, moderation, encrypted backups and tested restore, scoped logs without message contents/secrets, user deletion/export, usage/cost controls and release/rollback procedures. Separate dev, test and production. No new paid resources or public data processing until scope is approved.

Candidate entities (not implementation commitments): account (private authentication), profile/slug (public identity only when published), page_revision (structured layout/settings/blocks and owner), interest/skill/offer and visibility, asset (owner, rights, access), journal_entry, guestbook_entry, bookmark/link, connection_request, group/group_membership, project/project_member, conversation/message, consent_grant, editorial_source/story/transmission, moderation_report/action/appeal and deletion record. Scope personal retrieval by user and authorization; public index contains published opt-in fields only. Do not store hidden personal data in public JSON, client bundles, build logs or telemetry.

Potential API surface: public news/transmissions/pages/search; authenticated own-page draft/preview/publish/export/delete; invitation request/accept/decline/block; authorized guestbook comments/approval/report; groups and projects; private Council conversation; explicit publish-candidate permission; human moderator actions and appeal. Specify input schemas, object-level permissions, request limits, deletion and failure cases before implementation. Public search never sees drafts, blocked or private records. Build no production write endpoints until authorized. Vendor selection should compare access, privacy controls, operational burden, actual pricing/quotas and portability.

## 8. Website and visual language

See WEBSITE_OUTLINE.md for routes, desktop/mobile structures and flows. Retain a consistent neutral outer shell (League navigation, accessibility, safety, account controls), allow each personal world to express its own design inside that shell. The public editorial home should feel like an idiosyncratic magazine and a doorway to an exploratory web, not a corporate dashboard. Editorial typography can use the existing tested palette and character while personal themes vary widely. Reduce visible bureaucracy; keep real safeguards quiet and legible at the appropriate moments.

## 9. Delivery sequence and evidence gates

Phase 0 — verified editorial foundation (existing). Council journal, five initial dated news entries, archive, local draft tools, Pages release. Baseline 8c212dd verified by run 47417408387: 20 packaged browser groups, nine exact public asset hashes and mobile smoke. Source-link tests do not independently authenticate factual news content. Preserve this baseline and archive.

Phase 1 — public world + page studio (next, reversible, no new personal-data service). Separate editorial/discovery navigation; build a local design studio with at least three genuinely distinct starter layouts and a blank start, optional modules, safe theme changes, mobile/reader preview, local JSON export/import and clear no-publication state. Add an explicitly labelled design fixture only if useful. Provide an actual news/archive navigation path and retain original transmissions. Acceptance: users can make two visibly different pages without a network write; exported design imports accurately; unsafe content is rejected; keyboard/mobile and no-data network behavior tested; exact live release and visual screenshots verified. Obtain owner visual feedback before locking layout. No backend procurement in this phase.

Phase 2 — private real-member pilot (authorization gate). Select and configure secure backend/auth, data schema, access control, upload restrictions, privacy/rights, moderation, human appeals, account deletion/export, and operational limits. Only invited, willing testers after explicit consent; no fabricated members. First real experience: create pseudonymous page, preview, publish with selected visibility, browse explicitly discoverable profiles, opt-in guestbook. Acceptance: cross-user read/write and private visibility tests, invitation/consent, abuse handling, backup/restore and deletion test, owner acceptance and real tester feedback. Start tiny; no automatic public indexing or open messaging.

Phase 3 — creative discovery and small groups. Topic/skill/offer search with clear inclusion control, links/web rings, opt-in introduction requests, accepted connections, Quack Packs and projects. Begin with chronological, deliberate discovery and simple shared pages; no ranking economy. Acceptance: discoverability, decline/block/leave, visibility and group roles tested; at least one genuine voluntary use case with consent before claiming social value.

Phase 4 — live Council and shared culture. Secure AI runtime, private conversation with opt-in scoped memory, transparent citations/uncertainty, permissioned editorial candidates, human-review/correction flows, fresh news collection and curated publishing. Council can connect compatible real ideas without initiating contact or disclosing private data. Acceptance: prompt-injection/data-isolation tests, budget/rate caps, user control, verifiable citations, no fabricated social activity, tested continuity across sessions and meaningful real participation. Do not substitute scripts or randomization for intelligence.

Phase 5 — deliberate community opening (separate authorization). Public invitation, permissioned community discovery, sustainable moderation and operating capacity, documented terms/rights, privacy and data deletion, portable exports, public corrections, rollback and incident readiness. Actual participation should set the pace. Later optional capabilities (not MVP commitments): advanced isolated themes, collaborative document editing, private messaging, media, events and group web pages. Keep the original League archive and independence intact.

Work in parallel when useful; phases establish dependencies and release evidence, not a rigid schedule. No artificial deadlines or promise of autonomous execution. Historical archaeology remains open independently: 249 written records reviewed, 30 known partial, 219 unknown completeness, 19/80 wiki retrieval attempts, 26 incomplete dossiers and zero verified original video reviews at baseline.

## 10. Measures and stewardship

Product success: people can create a page they actually identify with, discover something interesting without joining, find someone through a shared curiosity, have a conversation that influences what the Council writes, or collaborate voluntarily. Qualitative consented feedback, accessibility, successful exports/deletion, useful matches and genuine finished or unfinished creative experiences matter more than time-on-site. Do not publish rankings or private analytics. Track operational safety and failure rates privately and minimally where approved.

Keep editorial evolution and cultural memory alive even during engineering. Record actual contributions, changed ideas and new lore, not artificial accomplishments. Respect the living directive if a new interaction makes a planned feature obsolete. Existing approved work and historical facts remain protected; report whether changes are tested and live. The League is the project; the site is one expression.
