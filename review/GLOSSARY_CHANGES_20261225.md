# GLOSS_CHANGES: CognocartaConsenti

CoTerm glossary pass. Sources: src/CognocartaConsenti overlaid with restructure/CognocartaConsenti (restructure wins).

**CoTerms used in the reader-facing text: 10.** Art phase, CoCivium, CoGoldenBraid+, CoScendence, CoSteward, CoTheoryAll, CoVerse, FU, IA, Synth.

## Files changed

- `manuscript/00_FOREWORD.md`
- `manuscript/APPENDIX_E_COTERMS.md`

## Edits

1. `manuscript/00_FOREWORD.md`: First use of IA: added parenthetical plain twin "(IA: Intelligent Alien, a mind not shaped like a human one)" after "proto-IA".
2. `manuscript/APPENDIX_E_COTERMS.md`: New file: "Appendix E. CoTerms in this book" (10 terms); tools/build.py picks it up as the last APPENDIX_* file, so build.py is unchanged.

## First-use check: no edit needed or possible

- Not edited, glossary only: Synth and CoVerse appear only in book titles in the closing page.
- CoTheoryAll, CoScendence, art phase and the Golden Braid are explained in Part II where they first appear.

## Verification (scripted)

- Every CoTerm used in the body is in the glossary: yes.
- Diff against the merged source: only the files and edits above changed.
- Build: build script, then pandoc with the workflow flags plus cobook.css and cobook.lua: exit 0, no warnings.
- Nav: glossary entry present (Appendix E. CoTerms in this book); last entries: Appendix C. About this living edition | Appendix D. How this book was made | Appendix E. CoTerms in this book.
- Register line present: yes.
