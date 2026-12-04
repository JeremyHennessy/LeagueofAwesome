# Source register — initial audit
Date: 2026-12-04. Distinguish records read and verified from historical leads. A source's inclusion is not endorsement of its authenticity or reproduction rights.

| ID | Source | Status | Scope / limitations |
|---|---|---|---|
| S001 | [Fan anniversary metadata/transcript file](https://github.com/jphastings/zefrank-theshow-20years/blob/main/episodes.json) | Fetched and parsed via GitHub; blob 667d6e0445d117e7e5e5e6501cee80af2df6cce2 | 249 unique IDs and dates; 985,957 HTML-description characters; 80 distinct historical wiki URL strings. Available-text notes now 57 (56 transcript-like, 1 community script-like). Fan mirror; transcript accuracy/completeness and rights unknown. |
| S002 | [TheTVDB](https://thetvdb.com/series/the-show-with-ze-frank) | Prior session reported 248 records | Catalogue lead; March 13 discrepancy remains unresolved against primary source. |
| S003 | [SIMKL](https://simkl.com/tv/4057/the-show-with-ze-frank/episodes/) | Prior session reported 248 records | Recheck listing coverage and independence. |
| S004 | [Internet Archive collection candidate](https://archive.org/details/theshow-with-zefrank) | Prior access unsuccessful; candidate only | Test exact archive item IDs, collection and metadata routes separately. All derived item URLs remain unverified. |
| S005 | [Original creator site](https://www.zefrank.com/) and historical wiki URLs | Prior original-site access unsuccessful; wiki pages not recovered | 80 exact URL leads in archive/wiki-links.json; attempt public archived captures. |
| S006 | [Earth Sandwich participant retrospective](https://duncan.co/earth-sandwich/) | Fetched 2026-12-04; participant post and 2026 update read | Participant record with later retrospective; distinguish event dates from publication dates. |
| S007 | [TED contemporary article lead](https://blog.ted.com/ze_frank_and_hi/) | Fetched 2026-12-04; contemporary article read | Fabuloso Friday evidence lead. |
| S008 | [Core77 Human Baton lead](https://www.core77.com/posts/5705/) | Historical lead; exact page/title not independently verified during this audit | Verify URL and claim before promoting to confirmed source. |
| S009 | [Michael Z. Newman, The Community as Artist: The Show with Ze Frank](https://web.mit.edu/comm-forum/legacy/mit5/papers/Newman-MiT5.pdf) | All four PDF pages retrieved and page images inspected 2026-12-04; contemporary 2007 conference paper | pp. 1–2: participatory production, wiki/forum, ORG, rituals, projects; pp. 3–4: amateur creative aesthetics and collaboration. Scholarly interpretation, not direct artifact verification or current census. |
| S010 | [Fabuloso Chess adjacent music wiki lead](https://joco.wiki.gg/wiki/Songs_from_Ze_Frank%27s_%22The_Show%22) | Weak indirect lead | Not sufficient evidence of game rules or outcome; use episodes and recover primary chess record. |

| S011 | [Duncan's other-half account](https://duncan.co/the-other-half-of-the-earth-sandwich-video/) | Search result read 2026-12-04; dated 2006-06-21 | Participant account confirms Spain and New Zealand collaboration. Original footage unviewed. |
| S012 | [Jeff Milner Earth Sandwich post](https://jeffmilner.com/index.php/2006/05/31/if-the-earth-were-a-sandwich/) | Search result read 2026-12-04; dated 2006-05-31 | Contemporary attempted coordination; not evidence of completed sandwich. |
| S013 | [Historical Earth Sandwich wiki lead](http://www.zefrank.com/thewiki/Earth_Sandwich) | HTTPS and Wayback listing attempted 2026-12-04; inaccessible through available tool | No conclusion of permanent loss. See wiki-link record. |
| S014 | [TheTVDB all-season listing](https://thetvdb.com/series/the-show-with-ze-frank/allseasons/official) | Search result read 2026-12-04 | Lists June 9 and June 12; supports date labels, not source fidelity. |

| S015 | [Ze Frank retrospective interview excerpt, LinkedIn Learning](https://www.linkedin.com/learning/creative-inspirations-ze-frank-comedic-digital-savant/the-show) | Search excerpt read 2026-12-04 | Host describes evolving audience-created Sports Racer mythology. Full interview unreviewed. |
| S016 | [Contemporary fan reflection, Arcane Code, March 16 2007](https://arcanecode.com/2007/03/16/) | Search result read 2026-12-04 | Individual audience member credits creative participation; incorrectly/ambiguously anticipates March 16 as final episode, so not a census authority. |
| S017 | [Original Fabuloso script discussion lead](http://www.zefrank.com/thewiki/Talk:Fabuloso_Friday/The_Script) | Original URL and Wayback listing attempted 2026-12-04; inaccessible via tool | Exact attempts recorded in wiki-links.json; surviving script-like record 060 remains available via S001. |

| S018 | [Jonathan Coulton, Crossover](https://www.jonathancoulton.com/2007/03/09/crossover/) | Search result read 2026-12-04; dated 2007-03-09 | Participant confirms covers on previous day's show; no audiovisual review. |
| S019 | [Jonathan Coulton, Ze Frank Songs](https://www.jonathancoulton.com/2007/08/24/ze-frank-songs/) | Search result read 2026-12-04; dated 2007-08-24 | Later participant account and reported recording availability; rights unknown. |
| S020 | [Historical Fabuloso Chess wiki](http://www.zefrank.com/thewiki/Fabuloso_Chess) | Direct and public archive listing attempted; inaccessible | No permanent loss inferred. See wiki-links.json. |
| S021 | [Sullivan and Fadde, Guerrilla Video](https://parlormultimedia.com/twitest/sullivan-fadde-2010-05) | Search excerpt read 2026-12-04 | Later scholarship about amateur aesthetics and Ugly MySpace. Full article unread. |
| S022 | [Interconnected, Ze Frank on ugly](https://interconnected.org/home/2012/05/22/ze_frank_on_ugly) | Search excerpt read; dated 2012-05-22 | Later retrospective and video lead, not verification of contest results. |

## Audit findings
The current index matches S001 for every identifier, date and HTML description length. All 80 wiki URL strings and their episode-ID arrays match the extracted upstream links. The baseline index's 15 review notes were present and nonempty; 12 additional available records read during batch 003. This is a metadata/structural audit, not a new substantive review of all 249 records or a re-verification of every historical claim. The project register now contains 28 rows, some motifs/infrastructure. Source references in it need case-by-case verification; P001–P006 dossiers initiated; none is complete.

## Rights
No license or permission to reproduce full scripts, lyrics, videos, images or user contributions has been verified. Keep source pointers, original analysis and factual metadata only; respect takedown requests and access limits. No public member identity archive.

## Retrieval ledger
- 2026-12-04: S001 via GitHub fetch_file. Parsed full JSON; compared against current index and wiki link mapping. No discrepancies in compared metadata. No full transcript re-publication.
- Prior-session S004 and S005 access failures are reported in docs/STATUS.md; exact request metadata not preserved. Reattempt and record precisely rather than asserting permanent unavailability.
- 2026-12-04 batch 003: refetched S001 pinned blob; read 003–011, 056, 060, 061; matched all 249 metadata records and 80 wiki mappings. S006 and S007 fetched and read; S011–S012 search results examined. Original wiki HTTPS equivalent and Wayback listing inaccessible through web tool. Followed TED links https://www.zefrank.com/wiki/index.php/Main_Page and https://www.zefrank.com/theshow/archives/2006/06/060906.html; both inaccessible. Exact item https://archive.org/details/zefrank-theshow-245 and metadata https://archive.org/metadata/zefrank-theshow-245 both inaccessible. No HTTP status asserted, no circumvention attempted; March 13 remains unresolved against primary material.
- 2026-12-04 batch 004: read S001 records 012–021, 057–059 and 070 in full as available; pinned metadata and wiki map match all prior records. Recovered S009 paper via public web open and inspected page screenshots 1–4. S015–S016 search excerpts examined; no claim of complete source review. S017 direct URL and https://web.archive.org/web/200606*/http://www.zefrank.com/thewiki/Talk:Fabuloso_Friday/The_Script returned inaccessible URL errors; HTTP status and archive availability unknown. No original video watched. 
- Next: 022–031; prioritize 081, 085 and 106 as project anchors, plus public archive alternatives.

- 2026-12-04 batch 005: complete available text 022–031,075,081,083,085,105,106 examined. Initial upstream version-check failure resolved by refetch and pinned-blob comparison (no source change established); a later exact-blob API request failed 422, and final commit used refetched file matching pinned SHA and full metadata. S018–S019, S021–S022 search results examined; S010 fan wiki excerpt read but page inaccessible. Direct chess wiki and https://web.archive.org/web/200608*/http://www.zefrank.com/thewiki/Fabuloso_Chess inaccessible through web tool. Local raw GitHub download failed DNS resolution; standalone Python validator not run, equivalent connector checks performed.
- Next: 032–042 and anchors 076–079,082,084 as feasible.
