# MOVES: CognocartaConsenti

Word count: 11,716 -> 12,092 (+3.2%; almost all of the added words are the required credit text, which appears twice in this short book).

## Files (new tools/build.py included)
- 00_ABOUT.md -> split into 00_FOREWORD.md, APPENDIX_C_ABOUT.md and APPENDIX_D_HOW_MADE.md
- PART_I_THE_CHARTER.md, PART_II_FOUNDATIONS.md: same names (cross-references updated)
- PART_IV_FIELD_GUIDE.md -> PART_III_FIELD_GUIDE.md (now Part III; the closing page stays at its end)
- PART_III_COVERAGE_MAP.md -> APPENDIX_A_COVERAGE_MAP.md
- New: APPENDIX_B_FIELD_GUIDE_TABLES.md (the two long tables from field guide sections 5 and 6)
- tools/build.py: order = 00_FOREWORD, PART_* (Roman order), APPENDIX_* (letter order).

## Metadata change (Draft2Digital needs the same change)
- Author in tools/build.py: "CoCivium" -> "rick Ballard, CoSteward the least, CoCivium".

## New order
Foreword | Part I: The Charter | Part II: Foundations | Part III: A Field Guide for Governments and Authorities | If this book gave you something | Appendix A. Coverage Map | B. Field guide tables | C. About this living edition | D. How this book was made

## Moves
- Foreword = the two opening paragraphs of "About this living edition" + its edition note + Credits. The Credits keep the existing first-draft credit word for word ("a June 2026 research draft prepared from public sources by a research collaborator"). Foreword: 313 words.
- "How to read the Charter", the parts list and the forks note -> Appendix C (parts list updated to the new numbering). The made, checked and steward paragraphs, contact image and source line -> Appendix D (+ Credits and thanks).
- Coverage map (old Part III): this is method and audit material -> Appendix A ("This part answers" -> "This appendix answers").
- The field guide's tables "Mapping articles to existing law" (14 rows) and "Measuring it" (10 rows) -> Appendix B; the lead-in sentences now point to Appendix B.

## Cross-reference fixes (scripted)
- "Part III" (coverage map) -> "Appendix A": Part I intro, Part II (Stewardship), field guide (commons pack).
- "Part IV" (field guide) -> "Part III": Part II (Evolution by testing), the field guide's own heading.
- "Steward. … among them rick Ballard, a retired…" -> "rick Ballard, CoSteward the least, CoCivium, a retired…".

## Noted, not changed
- The source gives no licence (build.py says only "Free living edition"), so the Foreword states none. The steward should confirm one.

## Attribution (all four books)
- Foreword "Credits" section, the "How this book was made" appendix and the closing page ("If this book gave you something") now carry: "rick Ballard, CoSteward the least, CoCivium" and "All CoCivium fronts: github.com/CoCivium."
- Foreword and "How this book was made" thank Claude, ChatGPT, Gemini, Meta AI and other frontier models; open-source models and their communities; FU (Ficus Unbound, CoCivium's proto-IA); state "No single AI is ever the sole author" and leave the credit open; include "We owe it all to all"; thank the millions of past contributors (26.5+ years of R&D) and those still to come (models not yet made, people not yet reviewing or contributing, all beings who may wish to influence or change the work). No specific contributions invented; existing named credits kept word for word; no new personal names or email addresses; contact stays the existing image.

## Verification (scripted: restructure/_scripts/verify.py)
- Headings: none lost except as listed; code blocks: none lost; every Appendix/Chapter/Part/Article/entry cross-reference resolves; no "Preface", "at the back" or "next page" pointers left.
- Test build with cover/, tools/ and the new manuscript passes; EPUB nav reads Foreword, chapters, closing page, appendices.
