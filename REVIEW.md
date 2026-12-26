Majors: 1. Minors: 4.

# REVIEW: Cognocarta Consenti, edition 0.9 (Charter text 0.3) (W38, 26 Dec 2026)

Cold self-review by the drafting Claude session, re-reading the whole diff against base before writing this file. It is not an independent review. The one major is fixed in this overlay.

## Major (fixed)
1. **False credit for the new edition.** The Foreword and Appendix D said the steward had read "every edition, this one included"; for 0.9 that would be false. Now: every edition up to 0.8.

## Minors (open)
1. Part II's "Further reading" works are library books with no links, so they have no archive links; Appendix G covers web sources only.
2. WP06 has no public link yet; Appendix G says so.
3. Part III sections 7 and 8 were renumbered 8 and 9; the only cross-references (Appendix B to sections 5 and 6, CS-25 to section 6) are unaffected. Outside links to "section 7/8" would need updating.
4. Two of the steward's essays used in Appendix G are CITE-WITH-UPDATE precursors (Coreharmonic Directives, Global Village Buyback); each says what needs updating.

## Checks
- Charter text unchanged: Part I is byte-identical from the edition note onward (checked by script); only a skip line was added under the Part I heading. All 37 articles untouched.
- Licence: CC BY-SA 4.0 kept (Foreword, build metadata, LICENSE untouched).
- Research collaborator's credit: the Foreword sentence and both Appendix D sentences are unchanged, word for word (checked by script); no name added.
- WP06 retelling: labels [EST] (GDPR Articles 15, 16, 20), [INT] (limits), [HYP] (with falsifier and a review date, end of 2028).
- Also fixed (cold review A3, minor 2): the CoTog tune is now said to be drafted with Claude, in Part II and Appendix D.
- Privacy: no private names; no local paths.
- Readability (Parts I–III; Part I cannot change): before avg 13.8, 3.4% over 35 (21 of 614); after avg 13.5, 1.8% (12 of 672).
- Build: build.py now puts 00_READING_PATHS.md first; workflow flags (--toc --toc-depth=2 --split-level=2) plus tools/cobook.css and tools/cobook.lua. EPUBCheck 5.1.0: 0 fatals, 0 errors, 0 warnings, 0 infos.
