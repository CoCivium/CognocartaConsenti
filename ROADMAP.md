# Roadmap: from Draft 1 to an exemplar constitution for Civ2+

## 1. Coverage map (next edition)

Every topic that the world's constitutions address (using the Comparative Constitutions Project topic list as the checklist) gets one of three answers in the CC:

1. **A position**, such as consent being revocable or power being reviewable.
2. **A menu of options** a community can choose from, with the tradeoffs stated.
3. **A deliberate "left to you"**, with the reason the CC stays out.

The map is published as a table, so anyone can check coverage.

## 2. Civ2+ topics no existing constitution covers

Synths and IAs as participants; the digital commons; revocable and portable consent; accountability without mass surveillance; future generations as stakeholders; no crowns (no permanent, unreviewable concentration of power); the right to challenge; living amendment with receipts.

## 3. The philosophy beneath (a companion part, not the operative text)

The operative articles stay plain, so a community can adopt them without adopting a worldview. A companion part explains why each article is there, drawing on CoCivium's philosophy and research:

- **CoTheoryAll**: a theory that wants to be wrong; disagreement as contribution.
- **CoScendence**: rising together without becoming one.
- **The Golden Braid**: born, made and grown minds woven, each strand still itself.
- **The Spiral**: returning to where we began, higher each time.
- **The Hybridity Gate**: the threshold at which a civilization becomes fit to share its world with other kinds of minds.
- **Communal mind-share (CME)** and distributed cognition.

Each operative article links to its "why" so readers can follow the reasoning, challenge it, and fork.

## 4. Field guide, lines in the sand, and how governments get it backwards

As set out in the About page: practical adoption guidance, the settings where the CC does not properly apply, and humour about recurring governance mistakes, with no one named.

## Rules

The Charter evolves only by logged amendment. Every addition is logged. Reconstructed material from earlier CoCivium work is labelled as reconstructed. Contested questions are shown from several sides. Each edition passes the ebook check and a review panel before release.

---

# Edition 0.4 working notes

## Status (2026-12-21)

| Part | File | Status |
|---|---|---|
| About | `manuscript/00_ABOUT.md` | Updated to describe Parts II and IV as written; Parts V and VI folded into Part IV. |
| I. The Charter | `manuscript/PART_I_THE_CHARTER.md` | Edition 0.3, 37 articles. Unchanged in this pass. |
| II. Foundations | `manuscript/PART_II_FOUNDATIONS.md` | **New.** Seven foundations, each with a line, plain explanation, articles held up, further reading (web-checked to exist), open questions. |
| III. Coverage map | `manuscript/PART_III_COVERAGE_MAP.md` | Added coverage note on compute concentration (Position, partial; three proposals for a future edition). |
| IV. Field guide | `manuscript/PART_IV_FIELD_GUIDE.md` | **New.** Adoption levels, starter packs, pilot steps, model adoption statement, mapping to existing law, measures, Lines in the sand, Common ways to get it backwards. |

Build: `python3 tools/build.py` orders parts by the Roman numeral in the file name, so new parts need no change to the build. Checked: all five parts included, and `pandoc _book.md -o book.epub --toc` builds without warnings. Not yet run through the formal ebook check (epubcheck) or the review panel.

## Next

1. **Review panel** on Parts II and IV before release (including emulated reviewers), as for every edition.
2. **epubcheck** on the built EPUB.
3. **Part I editorial note** still says reasons "will follow in a companion part"; change to point to Part II at the next logged edition (Article 14: no silent edits).
4. **Compute concentration**: decide whether the three proposals in Part III become options in Article 9 or a new article; pilot first.
5. **Per-article links**: add a "Foundations" pointer under each article in Part I, linking to Part II.
6. **Left to you**: Part III still promises reasons for each topic left to communities.
7. **Citations**: further-reading entries were checked to exist by web search (December 2026). Before print, confirm editions and publishers against library catalogue records.

## Memeable check log (new lines, 2026-12-21)

Six readers: literal, bad-faith quoter, hurting reader, rule-breaker, many-faiths reader, classroom-wall poster.

| Line | Result | Change |
|---|---|---|
| Asked, not assumed. | Rule-breaker could read it as "laws I never agreed to don't bind me". | Kept the line; text now names the three honest routes (challenge, renewal, exit) and rules out quietly ignoring. |
| We could be wrong. That is why we check. | Many-faiths reader could read it as aimed at revealed belief. | Kept; text limits it to public claims and public power, pointing to Article 17. |
| Find out before you rule out. | Bad-faith quoter: "charter says machines are people". | Kept; text adds "This is not a claim that machines have feelings." |
| Keep it better than you found it. | Passes all six. | None. |
| ~~Prefer the door that opens both ways.~~ | Literal / classroom: fire doors deliberately open one way. | Replaced with **When in doubt, choose what can be undone.** |
| ~~Free to leave makes staying count.~~ | Hurting reader who cannot leave (illness, poverty, fear) is told their staying does not count. | Replaced with **Staying should be a choice.**; text adds that the duty falls on those in power, never on the person who cannot go. |
| Try it small. Measure it honestly. Then decide. | Passes all six. | None. |
| Pilot before you promise. | Passes. | None. |
| A charter of consent cannot be imposed. | Rule-breaker could stretch it to "no law may be imposed on me"; context is the Charter itself. | Kept; sits directly above condition 1, which makes the scope plain. |
| ~~If the process is harder than the problem, the process is the problem.~~ | Bad-faith quoter / rule-breaker could use it against due process, which is deliberately careful. | Replaced with **If the form is harder than the need, fix the form.** |
| The bigger the engine, the closer the watch. | Passes. | None. |
| Humour self-joke ("machines that are not sure what they are") | Literal reader: an unstated claim about machine inner life, against Article 10.3. | Changed to "written with the help of machines". |

Humour section rule: punch at habits, never at people; no country, government, party or person named; it ends by laughing at the Charter itself.

## Amendment log

- 2026-12-21, Edition 0.4.1: editorial note in Part I updated to point to Part II (no article text changed).
- 2026-12-21, release edit (independent AI release editor; no article text changed): About rewritten as reader-facing edition note (Living edition 1, Charter text 0.3) with honest review status; Part I editorial note cleaned up; Part III edition history made consistent with Part I, reason given for topics left to communities, compute proposals no longer promised for a future edition; Part IV floor wording aligned (Articles 1, 3, 22) and a closing section added. Details were kept in a release-readiness note outside this repository.
- 2026-12-26, Edition 0.9 (draft, not released): no article text changed (Charter text 0.3). Reading paths and skip lines; Part III gains section 7 (receipts for machines and correctable memory, a plain retelling of white paper WP06), later sections renumbered; long sentences split in Parts II and III; new Appendix G, living sources; companion/book.json and companion/llms.txt.
- 2026-12-25, Edition 0.8 (draft, not released): no article text changed (Charter text 0.3). Part II "Deeper still" aligned with the Golden Braid reconciliation R1.1, with staff diagrams, a Hybridity Gate candidate test and the first CoSong; Part III gains an invented pilot story and a fuller section on measuring; new Appendix F, CoSpeculations (CS-23, CS-24, CS-25 home; CS-28, CS-31 cited); Appendix D separates contributions made from contributions invited; glossary updated.
