# REVIEW S1: Cognocarta Consenti (cold independent editor, 25 Dec 2026)

**Critical: 0. Major: 0. Minor: 5.** Verdict: **SHIP** (subject to merge step M1 below).

## Checks
- (a) Integrity, by script across all files: the Charter (Articles 1–37) is unchanged except the editorial italic note's pointer ("see Part III" -> "see Appendix A"). No article text changed. Foundations: only two "See also" pointers changed. The coverage map is verbatim apart from "This part" -> "This appendix". The field guide is verbatim except that its two tables moved to Appendix B, word for word, with pointers left in sections 5 and 6. 00_ABOUT is split into Foreword, Appendix C and Appendix D. Every sentence is kept, with the parts list updated to the new order.
- (b) Continuity: Foreword -> Charter -> Foundations -> Field guide -> appendices. All Part and Appendix pointers updated consistently.
- (c) CoTerms: CoCivium and CoSteward are glossed in Credits. CoTheoryAll and CoScendence are glossed in Part II.
- (d) Cross-references: "Appendix A" (coverage and compute note), "Appendix B" (tables) and "Part III, the field guide" all resolve.
- (e) Edition notes are unchanged in substance. The research collaborator is credited as before (no name was added).
- (f) No emails, no private persons, no country, party or person named.
- (g) New build.py: Foreword, then Parts by Roman numeral, then APPENDIX_* in letter order. The workflow (`python3 tools/build.py .` + `--toc --toc-depth=2 --split-level=2`) runs unchanged and builds clean. The nav is correct. Rendered the Foreword, the Appendix B table and Article 3.

## Merge step (must do)
- M1. When applying to the repo, DELETE `manuscript/00_ABOUT.md`, `PART_III_COVERAGE_MAP.md` and `PART_IV_FIELD_GUIDE.md`. Otherwise the glob would also pick up both old Parts, duplicating the coverage map and field guide.

## Minor findings
1. The field guide's label changed from Part IV to Part III (a consequence of the coverage map moving to Appendix A). All in-book references are updated, but ROADMAP.md (items 4 and 6, and the status table) still uses the old numbering. Update it, and log the renumbering in the release notes (README promises that every change is logged).
2. The workflow uses `--toc-depth=2`, so the TOC lists all 37 articles, not only level-1 headings. This is arguably right for a charter. Leave it, or set it to 1 if the steward wants a strict level-1 TOC.
3. The edition note says "read and edited by its human steward", while Appendix D says "No human reviewer has checked this edition yet". Both are carried over from src and are compatible (editing is not review), but the wording could be clearer.
4. Heading style mixes "Part III: …" (colon) with "Appendix A. …" (full stop). This is as the steward specified for appendices. Fine.
5. The Appendix B tables are three columns wide and fit a phone screen. OK.
