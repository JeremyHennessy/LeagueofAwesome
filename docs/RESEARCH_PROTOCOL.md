# Research protocol and evidence standards

## Source hierarchy
1. Creator-published or creator-authorized original video, manuscripts and project announcements; contemporary participant artifacts (primary for their own actions).
2. Preserved wiki/community transcriptions and captures, with version/timestamp; distinguish creator text from community editorial material.
3. Contemporary independent journalism, academic analysis and verifiable participant accounts.
4. Retrospective accounts, fan mirrors and catalogues. Use for discovery, not automatic proof of accuracy or completeness.

An accessible copy of an original work is not necessarily authorized for republication. Record source rights independently of source confidence. For every important claim use dated source references and cite the smallest sufficient section/episode. Avoid verbatim reproduction; use original concise summaries. Preserve content warnings and contradictions without sensationalizing. Avoid republication of private personal content.

## Evidence labels (claim-level)
- CONFIRMED: direct adequate source or independently corroborated factual evidence.
- REPORTED: source says something happened; outcome/artifact not independently verified.
- INFERRED: explicit reasoned interpretation, with source and caveat.
- FICTION/SATIRE: historical creative mythology, not factual history.
- NEW_LORE: proposed or adopted revival fiction; not original canon.
- LEAD: source pointer or search hit not yet examined.
- UNKNOWN: unresolved, incomplete, contradictory or inaccessible evidence.
Never collapse these into a single 'verified' flag.

## Episode record lifecycle
The current archive/episodes.json schema is v1. Retain its existing IDs and fields; new evidence may be appended compatibly. Review statuses:
- indexed_not_reviewed: metadata only.
- transcript_reviewed: full *available transcript-like* record read and original note written; not proof the original is complete.
- script_reviewed: full available script/manuscript-like record read and original note written; not proof of original authorship or actual performance. Batch 003 adds this compatible status to distinguish record 060 from ordinary transcripts. Track transcript and script review counts separately; their sum is available-text reviews.
- unavailable_documented: only after a recorded retrieval process and reason. If text was previously reviewed, preserve that status and record unavailable *other* sources separately.
Separate video_review_status: not_reviewed, partial_reviewed, reviewed, unavailable_documented. Only use reviewed if actual full audiovisual content inspected. Record transcript completeness independently: unknown, partial_known, apparently_complete_unverified, verified_against_video. Original manuscript authenticity is separately unknown or verified with evidence.

Newly reviewed records use reviewed_on, review_source_blob_sha, review_material_type, transcript_completeness and review_motifs where appropriate. Prior notes are preserved without invented retrospective completeness metadata. Every completed new review must retain the exact source URL/blob/version and date; original summary, themes, projects/motifs, relevant source anchors, uncertainty, and who/what actually contributed. Where current records lack explicit completeness or source-access information, mark unknown rather than retrospectively inventing it. A later schema migration must preserve every original note and track changes. Never claim to have watched video by reading transcript.

## Project dossiers (proposed canonical fields)
Stable project ID; name/aliases; type (project, ritual, motif, community infrastructure, external highlighted initiative); status; earliest/latest dated references; original premise; organizer and voluntary roles; mechanics; artifacts and links; reported results vs verified outcomes; missing sources; creator/contributor credit as appropriate; rights; modern lessons and separate proposed adaptation. Store only necessary public historical attribution; do not create a member roster. If duplicate, merge references and redirect IDs without erasing provenance.

## Source retrieval and closure
For each lead record: exact requested URL, date UTC, source category, access method, outcome (recovered/partial/not found/blocked/rights-restricted/duplicate/irrelevant/privacy-excluded), archived capture timestamp where known, source version, and next step. Retry using meaningful alternatives: original public URL, public archive capture, search for title/date and independent period coverage. Do not circumvent private access or access restrictions. Where public historical pages contain personal details, retain only nonidentifying factual notes. A blocked site is not evidence the material never existed.

## Theme coding
Initial codebook: curiosity/skepticism, creative experimentation, participation, cooperation across boundaries, kindness, belonging, self-deprecation, accountability, public benefit, media literacy, satire/fiction, deadlines/closure, friction/conflict. Treat as provisional; refine after reviewing the whole corpus. Include counterexamples and uncertainty. Never claim the frequency of a theme from a partial convenience sample; if reporting counts, state denominator, method and review status.

## Batch review and acceptance
1. Fix source version and list target IDs. Retrieve complete available records; read in a manageable batch (suggested 8–12 typical episodes, fewer when long). Use project anchors selectively without losing chronological progress.
2. Write distinct original notes; review source completeness and any potential transcription problems. Cross-link projects and motifs, do not reproduce scripts/lyrics.
3. Audit each new note for unsupported detail, omission of a material caveat, misclassified satire and privacy/rights. Verify important claims with another accessible source where possible.
4. Update data and Markdown status together. Run validator; compare the actual source IDs/dates/lengths and link lists against the pinned source when available. Check previous review notes unchanged unless documented corrections.
5. Publish a commit only for substantive verified changes and read back actual head and files. Report reviewed/total, unavailable separately, video review, projects/dossiers, links investigated, and precisely what remains. No count increments for failed retrieval or generated filler.

## Search saturation
Track corpus, original site, public archives, wiki, ORG/forum public traces, participant artifacts, contemporary independent press/scholarship, and retrospective corroboration as distinct source classes. Two full follow-up sweeps without new material projects after all known leads have dispositions may close the bounded project-discovery phase. This is not a claim to have recovered all historical Internet activity.

## Owner-directed use of historical research (D008)
Distinguish historical fact, extracted principle, recognizable tradition, contemporary need and original proposed design. Historical project dossiers preserve evidence and mechanics; no historical project is a default relaunch task. Retain previous notes and distinguish new interpretations from creator intent. Cultivate the Council's own original personality rather than impersonate the host or replay old scripts.
