# REVIEW_G1: CognocartaConsenti glossary pass

Reviewer: independent cold review, 25 December 2026.

**Majors: 0.**

## Findings
- Coverage: complete. "receipt" (atlas variant of CoReceipt) is used throughout as the Charter's own defined word (Article 4), not as a CoTerm; no entry needed.
- Definitions match Part II "Deeper still" (CoTheoryAll, CoScendence and its art phase, Golden Braid) and the atlas. IA = Intelligent Alien.
- MINOR, fixed: the Golden Braid entry's "elsewhere" note used G_dSide, a CoTerm the book never defines. It now says it in plain words.
- First-use note: one IA clause in the Foreword Credits. Accurate. The Foreword is still one page in sense (one clause added).
- Appendix C's parts list names only Appendix A, as before; it needs no change for Appendix E.
- Privacy: clean (the first-draft credit stays word for word, with no name). Diff: Foreword clause and the new APPENDIX_E_COTERMS.md only.
- Build: OK. build.py picks up APPENDIX_E in letter order; nav ends Appendix E; render OK.

## Method
- Pre-glossary state rebuilt as src/<Repo> overlaid with restructure/<Repo> (CognocartaConsenti: the three files the restructure renamed were dropped). Full diff against the merged copy; gloss and gloss_out compared byte for byte.
- Coverage by script: every atlas term and variant (coterm_atlas_r0.json, terms + long_tail), every Co[A-Z] coinage and every "+" coinage in the reader-facing text (glossary excluded, URLs excluded), checked against the glossary entries; companion terms also checked case-insensitively and read in context.
- Definitions read against the book's own uses and the atlas; steward-settled meanings checked (IA = Intelligent Alien; OE; CoLaws never "laws").
- Privacy: added text scanned for emails and two-word proper names.
- Build: tools/build.py, then pandoc with the workflow flags plus kit cobook.css and cobook.lua; nav read and every nav link resolved; glossary page rendered with kit/render.py.

## After reading GLOSS_CHANGES.md
- Its account matches what was found here. No new issues.
