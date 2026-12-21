# Cognocarta Consenti: Coverage Map R0

*Draft R0, 2026-12-20. Unpublished working document. Maps the CC Charter (Part I, Edition 0.1) against the topic taxonomy that the Comparative Constitutions Project (CCP) uses to code national constitutions on Constitute (constituteproject.org).*

---

## 1. How this map was built

1. **Taxonomy.** CCP tags constitutional passages with "300+" topics ([about page](https://constituteproject.org/content/about); [CCP site](https://comparativeconstitutionsproject.org/?p=1123)). The Constitute topics index page draws its list with JavaScript, so a plain fetch shows an empty "Constitutional Topic Pages" heading. Direct network access to constituteproject.org was also blocked from this workspace. So the taxonomy was rebuilt from pieces: (a) the group and subgroup pages that could be fetched, each listing its "Topics included"; and (b) single topic pages, each showing its parent category.
2. **Charter.** Read in full from `manuscript/PART_I_THE_CHARTER.md` (Edition 0.1, December 2026): Preamble, 15 articles, Closing. Fetch succeeded.
3. **Unit of mapping.** Mapping 300+ leaf topics one by one would mostly repeat itself. Each row is a CCP **subgroup or leaf topic**, or a small bundle of closely related leaf topics. That gives 103 rows across 11 top-level groups.
4. **Classification.**
   - **POSITION**: the Charter states a rule (article cited).
   - **OPTIONS**: the Charter sets limits and lets the community choose (cited "Options" block, or a choice the article clearly leaves open within stated limits).
   - **LEFT TO YOU**: the Charter stays out on purpose. **Caution:** the Charter never lists what it leaves out. Every LEFT TO YOU here is *inferred* from its design: subsidiarity (Art 7.1), partial adoption (Art 15.2), its stated method of positions plus options "where reasonable people differ", and its non-partisan stance. Treat these as proposals for the authors to confirm.
   - **GAP**: not yet addressed, and a living civic framework would reasonably be expected to address it.
   - Some rows are POSITION with "(partial)". The Charter covers the core, but a gap note in §4 proposes how to strengthen it.

### Verified vs inferred

| Item | Status |
|---|---|
| 11 top-level groups: Principles and Symbols; Culture and Identity; Rights and Duties; Executive; Legislature; Judiciary; Elections; Regulation and Oversight; International Law; Federalism; Amendment | **Verified as category labels** on individual topic pages (e.g. `region` → "Principles and Symbols"; `lang`, `offrel` → "Culture and Identity"; `em` → "Executive"; `econplan`, `legini` → "Legislature"; `levjud` → "Judiciary"; `ecom` → "Elections; Regulation and Oversight"; `sub` → "Federalism"; `amend` → "Amendment"; `intlaw` → "International Law"; `bank`, `telecom`, `illsub` → "Regulation and Oversight"; `dignity`, `health`, `conright` → "Rights and Duties"). That these 11 are the *complete* top-level set is **inferred**. Constitute's index says it visualises "roughly seventy topics", and there may be a further group not seen here. |
| Rights and Duties subgroups (9): Citizen Duties; Civil and Political Rights; Economic Rights; Enforcement; Equality, Gender, and Minority Rights; General Duties; Legal Procedural Rights; Physical Integrity Rights; Social Rights | **Verified** (group page) |
| Leaf lists for Civil and Political Rights (25), Physical Integrity Rights (6), Equality/Gender/Minority Rights (30), Citizen Duties (4), General Duties (2) | **Verified** |
| Executive subgroups (6): Cabinet; Executive Independence and Power; Head of Government; Head of State; Military; Structure of the Executive. Structure of the Executive leaves (4) | **Verified** |
| Legislature subgroups (8): First Chamber; Legislation; Legislative Independence and Power; Legislative Rules and Restrictions; Removal and Replacement; Second Chamber; Special Legislation; Structure of the Legislature | **Verified** |
| Judicial Autonomy and Power leaves (10); Electoral Courts subgroup exists | **Verified**. Other Judiciary subgroup names are **inferred**. |
| Regulation and Oversight subgroups (4): Elections; Independent Agencies and Commissions; Media and Communications; Social Issues | **Verified** |
| Elections subgroups Suffrage and Turnout (4 leaves) and Electoral Rules and Regulations (5 leaves) | **Verified** |
| International Law subgroups (3): Explicit References to Int. Law (4 leaves); Foreign Policy; Treaties | **Verified** |
| "Basic Principles" page (14 leaves), treated here as part of Principles and Symbols | **Verified** list. Its placement under Principles and Symbols is **inferred**. |
| Leaf topics in Social Rights, Economic Rights, Legal Procedural Rights, Enforcement, Culture and Identity, Federalism, Amendment | **Mostly inferred** from general knowledge of the CCP scheme. A few leaf pages were seen (health, conright, freecomp, offrel, seprel, god, langprot, ethincl, fedrev, sub, em, medcom, govmed, telecom, bank, finance, spend). |

In the tables, column **Src** marks each row's topic name as **V** (seen on constituteproject.org this session) or **I** (inferred).

---

## 2. Summary counts (103 rows)

| Class | Rows | Share |
|---|---|---|
| POSITION (incl. 10 marked "partial") | 50 | 49% |
| OPTIONS | 9 | 9% |
| LEFT TO YOU | 15 | 15% |
| GAP | 29 | 28% |
| **Total** | **103** | |

Gap rows are grouped into **22 gap proposals (G1–G22)** in §4, plus 3 refinements.

By group:

| Group | Rows | POS | OPT | LTY | GAP |
|---|---|---|---|---|---|
| Principles and Symbols | 13 | 7 | 1 | 2 | 3 |
| Culture and Identity | 6 | 0 | 0 | 3 | 3 |
| Rights and Duties | 43 | 24 | 0 | 5 | 14 |
| Executive | 6 | 2 | 1 | 2 | 1 |
| Legislature | 8 | 4 | 3 | 0 | 1 |
| Judiciary | 6 | 2 | 1 | 2 | 1 |
| Elections | 7 | 2 | 2 | 0 | 3 |
| Regulation and Oversight | 4 | 2 | 0 | 1 | 1 |
| International Law | 3 | 1 | 0 | 0 | 2 |
| Federalism | 4 | 3 | 1 | 0 | 0 |
| Amendment | 3 | 3 | 0 | 0 | 0 |

The Charter is strongest on power, accountability, emergencies, amendment and federation. It is thinnest on the classic **rights catalogue**: equality and non-discrimination, conscience and religion, physical integrity, children, social and economic rights. It is also thin on **membership** (citizenship) and **external relations** (treaties, war).

---

## 3. The coverage table

### 3.1 Principles and Symbols

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 1 | Source of constitutional authority | V | POSITION | Art 2.1: authority rests on informed, specific, revocable consent. Art 15.1: no community is bound unless it chooses. |
| 2 | Motives for writing constitution | V | POSITION | Preamble: power without review decays, consent can't be assumed forever, the unborn and new kinds of mind need standing. |
| 3 | Type of government envisioned | V | OPTIONS | Art 3 and Art 6 Options: no fixed form. Any mix of assemblies, juries by lot, delegated voting, councils and referendums within the no-crowns limits. |
| 4 | Reference to fraternity/solidarity | V | POSITION | Preamble ("because we inherit together, we answer together"); Closing ("rise together without becoming one"). |
| 5 | Reference to science | V | POSITION | Art 5.2 (evidence and confidence levels); Art 10.3 (claims as falsifiable hypotheses); Art 14.2 (small-scale testing); Art 15.3 (pre-set success measure). |
| 6 | Ownership of natural resources | V | POSITION | Art 8.4: living systems are kept, not owned. Art 9.1–2: water and other commons may be used, not enclosed. |
| 7 | Regional group(s) | V | POSITION | Art 7.2–3: voluntary federation, with a right to leave on fair terms. |
| 8 | Colonies | V | POSITION | Art 7.3: a federation "does not own its members". Art 7.2: exit on fair terms. |
| 9 | Reference to country's history; reference to art; political theorists/figures | V | LEFT TO YOU | Communities write their own story. A non-national charter that anyone may adopt should name no national past, canon or heroes. Naming none also fits No Crowns. |
| 10 | National symbols, flag, anthem, capital, motto | I | LEFT TO YOU | Identity markers belong to the adopting community (Art 7.1, Art 15.2). |
| 11 | Oaths to abide by constitution | V | GAP | See G1. |
| 12 | Civil service recruitment | V | GAP | See G2. Art 6.2 (no wealth or connections needed) points the way but does not cover public employment. |
| 13 | Crimes of the previous regime / transitional justice | V | GAP | See G3. |

### 3.2 Culture and Identity

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 14 | Official or national languages | V | LEFT TO YOU | Which language is official is local. Floor: Art 6.2 plain language is a duty. Art 9.1: language is a commons. |
| 15 | Official religion; God or other deities; separation of church and state | V | LEFT TO YOU | The Charter takes no side on religion. Floor: Art 3.1 (no body, religious or not, holds unreviewable power) and Art 1. Freedom of belief itself is a GAP (row 23). |
| 16 | Protection of language use / minority languages | V | GAP | See G4. |
| 17 | Integration of ethnic communities; right to culture | V | GAP | See G4. |
| 18 | Citizenship: acquisition, loss, dual citizenship, stateless persons | I/V | GAP | See G5. The Charter never says who counts as a member of an adopting community. |
| 19 | Customs, traditional and customary law | I | LEFT TO YOU | Fits subsidiarity (Art 7.1), within shared standards (Art 7.4). |

### 3.3 Rights and Duties

**Civil and Political Rights**

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 20 | Human dignity | V | POSITION | Art 1.1–3. Dignity cannot be cancelled by office, majority, market or machine. It includes the right to be heard. Art 13.3: never suspended. |
| 21 | Freedom of expression; opinion/thought; assembly | V | POSITION (partial) | Art 6.4: peaceful dissent is protected, and disagreement is a contribution. No general free-speech clause: see G6. |
| 22 | Freedom of press | V | GAP | See G6. |
| 23 | Freedom of religion; conscience; conscientious objection | V | GAP | See G7. |
| 24 | Freedom of association (incl. trade unions) | V | GAP | See G8. |
| 25 | Freedom of movement | V | GAP | See G9. Art 7.2 gives communities exit, not persons movement. |
| 26 | Right to privacy | V | POSITION | Art 4.3–4: no general surveillance; watching a person needs a specific, reviewable reason and an end date; "privacy is a right of persons". |
| 27 | Right to information | V | POSITION | Art 4.2: public decision receipts anyone can read. Art 5.2: evidence shown. Art 9.4: publicly funded knowledge stays open. |
| 28 | Right of petition | V | POSITION | Art 6.3: anyone may challenge any rule or decision, with a timely answer and published reasons. |
| 29 | Claim of universal suffrage | V | POSITION | Art 6.1–2: everyone affected may take part, regardless of wealth, skill or connections. |
| 30 | Right to overthrow government | V | POSITION | Replaced by a peaceful route. Art 2.3–4: consent is revocable and renewed at intervals. Art 3.1: every power can be "ended". |
| 31 | Right to renounce citizenship | V | POSITION | Art 2.3: withdraw consent without penalty beyond losing what it made possible, and take your records with you. |
| 32 | Right to development of personality; right to protect one's reputation | V | POSITION (partial) | Art 1.1–2: not treated merely as a means, data source or cost. No reputation clause. |
| 33 | Right to academic freedom | V | GAP | See G10. Art 9.4 and Art 5 support it but do not protect inquiry itself. |
| 34 | Rights of children; rights or duties of parents | V | GAP | See G11. |
| 35 | Marriage, civil marriage, right to found a family | V | LEFT TO YOU | Family form is a culturally contested area the Charter avoids. Equality floor would come from G12. |
| 36 | Right to bear arms | V | LEFT TO YOU | Strongly partisan in some places. The Charter takes no position (the use of *public* force is G21). |
| 37 | Rights of debtors | V | LEFT TO YOU | Economic detail for local law (Art 7.1). Art 1.2 ("not merely a cost") is the floor. |

**Physical Integrity Rights**

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 38 | Right to life | V | GAP | See G13. Implied by Art 1 but not stated. |
| 39 | Prohibition of torture; cruel treatment | V | GAP | See G13. |
| 40 | Prohibition of slavery | V | POSITION | Art 1.2: no one may be treated merely as a means. |
| 41 | Prohibition of capital and corporal punishment | V | GAP | See G13. Art 12.3 (repair, then prevention, then punishment) leans against both. |

**Equality, Gender, and Minority Rights**

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 42 | General guarantee of equality; equality regardless of gender, race, religion, origin, language, sexual orientation, age, social or financial status, party, etc. | V | GAP | See G12. This is the largest single gap. "Every person" (Art 1.1) is universal, but there is no equal-treatment or non-discrimination clause. |
| 43 | Equality for persons with disabilities | V | POSITION (partial) | Art 6.2: participation without special skill. Art 11.3: no forced technology for essential services. Fuller rule: G12. |
| 44 | Right to self-determination; indigenous right to self-governance | V | POSITION | Art 7.2: communities may govern themselves, join others and leave. |
| 45 | Indigenous rights: representation, lands, prior consent | V | GAP | See G14. |
| 46 | Restrictions on rights of groups | V | POSITION | Art 7.4: shared standards (rights, safety, the commons) "cannot be voted away locally". |
| 47 | Mentions of social class | V | POSITION (partial) | Art 6.2: participation possible without wealth or connections. |

**Legal Procedural Rights**

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 48 | Fair hearing, right to be informed of charges, impartial tribunal | I | POSITION | Art 12.2: know the case against you, answer it, and an impartial decider. |
| 49 | Speedy/timely decision | I | POSITION | Art 6.3: timely answer with published reasons. |
| 50 | Presumption of innocence; protection from arbitrary detention (habeas corpus); no ex post facto laws; double jeopardy; right to counsel | I | GAP | See G15. |
| 51 | Remedies / restorative justice | I | POSITION | Art 12.1, 12.3: mediation first; repair, then prevention, then punishment. |

**Social Rights**

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 52 | Right to health care; education; shelter; social security; food and water | V/I | GAP | See G16. Art 11.3 assumes "essential public services" exist without saying anyone is entitled to them. |
| 53 | Protection of environment / right to a healthy environment | I | POSITION | Art 8.1–4 (trust for the future, guardian, living systems kept not owned). Art 9 (commons). |

**Economic Rights**

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 54 | Right to own property; inheritance; expropriation | I | LEFT TO YOU | The economic system is a partisan question the Charter avoids. Floor: commons cannot be enclosed (Art 9.2), and living systems are not owned (Art 8.4). |
| 55 | Right to competitive marketplace / monopolies | V | POSITION (partial) | Art 3.1: no *company* may hold power that cannot be reviewed, challenged and ended. |
| 56 | Protection of consumers | V | POSITION (partial) | Art 11.2 (explainable, reviewable, reversible automated decisions). Art 11.4 (open testing of wide-harm systems). |
| 57 | Right to work; just working conditions; right to strike | I | GAP | See G8. |

**Duties and Enforcement**

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 58 | Duty to pay taxes | V | POSITION | Art 9.3: users of a commons share in its care in proportion to use. (The tax system itself is G18.) |
| 59 | Duty to serve in the military; duty to work; duty to join a political party | V | LEFT TO YOU | A charter grounded in specific, revocable consent (Art 2.2) would not impose these. If a community does, it decides and records why. |
| 60 | Duty to obey the constitution | V | POSITION | Turned the other way. Art 15.1: no one is bound unless the community chooses. Art 2.3: consent can be withdrawn. |
| 61 | Binding effect of constitutional rights (incl. on private actors) | V | POSITION | Art 1.1 (no market or machine may cancel dignity). Art 3.1 (companies covered). Art 7.4 (shared standards bind every level). |
| 62 | Enforcement: constitutional complaint, ombudsman, human rights body | V(group)/I | POSITION (partial) | Art 6.3 (challenge anything); Art 15.4 (public self-report on shortfalls). No independent rights body: see G19. |

### 3.4 Executive

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 63 | Head of State; Head of Government (selection, term, removal) | V | OPTIONS | Art 3 Options: terms, renewal limits, rotation and sortition are chosen locally. Fixed limits in Art 3.2: every office has a term, a successor process and removal for cause. |
| 64 | Executive Independence and Power (decrees, veto, immunity) | V | POSITION | Art 3.3–4: power is lent; no office may enlarge its own powers, extend its own term or choose its own reviewers. Art 4.1: power is watched most. |
| 65 | Cabinet; Structure of the Executive (attorney general, deputy, ministries) | V | LEFT TO YOU | Organisational design is local (Art 7.1), within Art 3. |
| 66 | Emergency provisions | V | POSITION | Art 13.1–3: temporary, specific, reviewed. Each measure has an end date. Renewal needs a body that did not declare the emergency. Dignity, the right to challenge and No Crowns are never suspended. |
| 67 | Military: civilian control, deployment, commander-in-chief | V | GAP | See G21. |
| 68 | Attorney general / public prosecution independence | V | LEFT TO YOU | Structure is local. Independence follows from Art 12.2 and Art 3.4. |

### 3.5 Legislature

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 69 | Structure of the Legislature (chambers, size) | V | OPTIONS | Art 6 Options: representative councils, assemblies, juries by lot, digital deliberation. The community "chooses its mix and records why". |
| 70 | First Chamber; Second Chamber (selection, terms) | V | OPTIONS | Art 3 Options (terms, sortition) and Art 6 Options. |
| 71 | Legislation (initiation, approval, popular initiative, referendum) | V | OPTIONS | Art 6 Options (referendums, delegated voting). Art 6.1 (proportionate participation). |
| 72 | Legislative Independence and Power (oversight of executive, immunity) | V | POSITION | Art 3.1 (no unreviewable power, so no absolute immunity). Art 4.1 (power watched). |
| 73 | Legislative Rules and Restrictions (public sessions, publication of deliberations) | V | POSITION | Art 4.2: decision receipts (who, evidence, rule, result) kept publicly. Art 5.3: errors corrected in the open. |
| 74 | Removal and Replacement (dismissal, recall) | V | POSITION | Art 3.2 (removal for cause). Art 2.4 (renewable collective consent). |
| 75 | Special Legislation (finance, spending, economic plans) | V | POSITION (partial) | Art 4.2 (receipts). Art 8.2 (major decisions state their effects on future generations and the cost of reversal). Taxation and debt rules: G18. |
| 76 | Public finance: taxation powers, public debt limits | I | GAP | See G18. |

### 3.6 Judiciary

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 77 | Judicial independence | V | POSITION | Art 12.1–2: independent decision, impartial decider. Art 3.4: no office chooses its own reviewers. |
| 78 | Judge selection, tenure, salary protection, removal, retirement age | V | OPTIONS | Art 3.2 requires a term and removal for cause; tenure length is under Art 3 Options. Note the tension: life tenure would breach Art 3.2. |
| 79 | Constitutional interpretation; constitutionality of legislation; constitutional court powers | V | GAP | See G20. No one is named to interpret the Charter, and no process is set out for doing so. |
| 80 | Mediation and alternative dispute resolution | I | POSITION | Art 12.1: listening first. Mediation, then fair hearing, then independent decision. |
| 81 | Structure of the courts; specialised courts | V | LEFT TO YOU | Court design is local (Art 7.1), within Art 12. |
| 82 | Judicial precedent | V | LEFT TO YOU | Legal tradition (common or civil law) is local. |

### 3.7 Elections

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 83 | Suffrage: universal suffrage, restrictions on voting, indigenous right to vote | V | POSITION | Art 6.1–2: everyone affected may take part, proportionately, without wealth or connections. |
| 84 | Compulsory voting; electoral system and districts | V | OPTIONS | Art 6 Options (mechanism mix). Art 2 Options (process). |
| 85 | Scheduling of elections | V | OPTIONS | Art 2 Options (renewal every 4, 6 or 10 years etc.). Art 3.2 (terms). |
| 86 | Secret ballot | V | GAP | See G17. |
| 87 | Campaign financing | V | GAP | See G17. |
| 88 | Electoral commission; electoral courts | V | GAP | See G17. |
| 89 | Political parties (regulation, bans) | I | POSITION | Art 3.1: no party may hold power that cannot be reviewed, challenged and ended. Art 6.4: dissent protected. |

### 3.8 Regulation and Oversight

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 90 | Central bank; currency | V | POSITION (partial) | Art 2.4: a currency is a named example of collective consent that must be renewable. |
| 91 | Independent Agencies and Commissions (auditor, ombudsman, anti-corruption, human rights) | V | GAP | See G19. Art 8.3 creates one independent office (the guardian for future generations) but no general framework for watchdogs. |
| 92 | Media and Communications (telecom, state media, media commission) | V | POSITION (partial) | Art 9.1 (digital commons). Art 11 (technology accountable). Press freedom and state media: G6. |
| 93 | Social Issues (drugs and alcohol, gambling, etc.) | V | LEFT TO YOU | Moral and social policy is local. Charter floors (dignity, repair-first remedies) apply. |
| — | Corruption / conflicts of interest | I | *(within row 64 and 73: POSITION, Art 4.1–2)* | Not counted separately. |

### 3.9 International Law

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| 94 | Explicit references to international law; international human rights treaties; customary international law | V | GAP | See G22. |
| 95a | International organizations | V | POSITION | Art 7.3: federations exist to do together what members cannot alone, and do not own their members. Art 7.2: exit on fair terms. |
| 95b | Foreign Policy (war and peace powers); Treaties (ratification) | V | GAP | See G21 (war) and G22 (treaties). |

### 3.10 Federalism

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| F1 | Subsidiary unit government | V | POSITION | Art 7.1–2: decisions made at the smallest level able to make them well; self-government. |
| F2 | Federal review of subnational legislation | V | POSITION | Art 7.4: shared standards bind every level and cannot be voted away locally. |
| F3 | Secession / leaving a federation | I | POSITION | Art 7.2: leave on fair terms that protect the people affected. |
| F4 | Division of powers; fiscal federalism | I | OPTIONS | Art 7.1 sets the test (smallest competent level), and each federation applies it. |

### 3.11 Amendment

| # | CCP topic | Src | Class | CC answer |
|---|---|---|---|---|
| A1 | Constitution amendment procedure | V | POSITION | Art 14.2–3: proposed in public, tested small first, adopted with broad consent, every change recorded with its reasons. ("Broad consent" is not defined: refinement R1 in §4.) |
| A2 | Unamendable provisions | I | POSITION | Art 14.1: any part may be amended. Art 7.4 protects shared standards from local repeal, not from amendment. |
| A3 | Replacement / constituent process / ratification | I | POSITION | Art 14.4 (forks welcome). Art 15 (adoption in whole or part, by pilot, with a success measure and a way back out). |

*Row-count note: 103 classified rows (numbered 1–93, 94, 95a, 95b, F1–F4, A1–A3). The corruption line under 3.8 is a pointer and is not counted. Some rows bundle several CCP leaf topics.*

---

## 4. Gap proposals

Each proposal is a sketch for a future article or option. It aims to keep the Charter's spirit: consent, no crowns, accountability without surveillance, dignity, stewardship, many-sided fairness, no partisan positions.

- **G1. Oaths (row 11).** Office-holders publicly state which articles they serve under, and that statement goes on the record as a receipt (Art 4.2). Ordinary people are never required to swear loyalty, because adoption rests on consent (Art 15.1).
- **G2. Public service (row 12).** Public posts are open to all, filled by published criteria and fair competition, never by family, party or purchase. Appointments and their reasons are recorded.
- **G3. Past wrongs (row 13).** A community emerging from abuse of power may set up an open truth record. Remedies follow Art 12.3: repair first, then prevention, then punishment. No one is punished without the rights in Art 12.2.
- **G4. Language and culture (rows 16–17).** Everyone may use, teach and keep their own language and culture. Public bodies provide essential services in languages people understand where reasonably possible. A minority culture is part of the commons and cannot be enclosed or erased by a majority (Art 9, Art 7.4).
- **G5. Membership (row 18).** Membership of an adopting community rests on consent and a real connection (residence, birth, or being affected), on rules published in advance. No one may be left with no community at all. Leaving keeps one's records (Art 2.3). *Options:* how long residence takes, and whether non-members who are affected may vote locally.
- **G6. Free expression and media (rows 21–22, 92).** Everyone may seek, receive and share information and ideas. No public body may license, censor in advance or secretly fund speech. Publicly owned media are run at arm's length, with published editorial rules and their own reviewers (Art 3.4).
- **G7. Conscience and belief (row 23).** Everyone is free to hold, change or have no religion or belief, and to practise it without harm to others. No public benefit or office depends on belief. A community may allow objection on grounds of conscience to duties it imposes, with a fair alternative.
- **G8. Association and work (rows 24, 57).** People may form and join associations, including unions and cooperatives, and leave them. *Options:* a community sets its own labour floor (hours, safety, collective bargaining, strike rules) and records why. Forced labour is barred (Art 1.2).
- **G9. Movement (row 25).** Everyone may move within and leave a community. Limits must be specific, reviewable and time-bound, on the same terms as watching a person (Art 4.3).
- **G10. Inquiry (row 33).** Research and teaching are free from political direction. Publicly funded findings stay open (Art 9.4), and claims follow Art 5.2 (evidence and confidence).
- **G11. Children (row 34).** Children are persons with dignity whose views are heard in line with their age and maturity. Because they cannot yet give full consent, decisions about them must state their effects on the child, as Art 8.2 does for future generations. Parents act as stewards, not owners.
- **G12. Equality and non-discrimination (rows 42–43).** Everyone is equal before the Charter's rules. No one may be disadvantaged by public or private power because of who they are, what they believe, or how they think or are formed. Accessibility is a duty, not a favour. *Options:* a community may adopt time-limited, reviewed measures to repair past exclusion.
- **G13. Bodily integrity (rows 38–39, 41).** No one may be tortured, treated cruelly or degraded, killed or physically punished by public authority. This holds even in emergencies (extend Art 13.3). *Options:* none on torture. Communities record how their penalties meet the repair-first rule (Art 12.3).
- **G14. Indigenous and first peoples (row 45).** Peoples with prior ties to land keep a standing right of free, prior and informed consent over decisions affecting their lands and ways of life. This is Art 2.4 made specific. They may govern themselves (Art 7.2) within shared standards.
- **G15. Liberty and due process (row 50).** No one is detained without a specific, published reason, and every detention gets prompt review by an independent decider. No one is punished under a rule made after the act, or punished twice for the same act. Everyone is presumed innocent and may have help in answering a case.
- **G16. Basic needs (row 52).** *Options-style article:* each community decides how far it guarantees health care, education, shelter, food, water and social security, and how it pays, and publishes the choice. The fixed floor is that no one is denied essential services because of who they are or which technology they use (Art 11.3). This avoids a partisan stance on the welfare state while still making the question explicit.
- **G17. Clean elections (rows 86–88).** Votes are secret, because privacy is a right of persons (Art 4.4). Who funds a campaign, and how much, is public, because transparency is a duty of power. Elections are run and disputed before a body independent of those standing (Art 3.4). *Options:* spending limits and public funding.
- **G18. Public money and debt (row 76).** Taxes and spending are decided in public with receipts (Art 4.2). Major borrowing must state who repays and when, and counts as a decision affecting future generations under Art 8.2–3. *Options:* debt limits and the tax mix.
- **G19. Independent watchdogs (rows 62, 91).** A community keeps independent offices to audit public money, hear complaints, and report on how it meets this Charter (Art 15.4). Each has a fixed term, is chosen by a process the overseen bodies do not control, and publishes its findings.
- **G20. Interpreting the Charter (row 79).** No one is the Charter's final interpreter for life. Disputes over meaning go to an independent panel that publishes its reasons and confidence (Art 5.2). Any reading can be challenged (Art 6.3) or overtaken by amendment (Art 14).
- **G21. Force and war (rows 67, 95b).** Armed and police forces serve under civilian, reviewable authority and never hold a crown (Art 3). Using force abroad, or declaring war, requires a fresh public decision with stated reasons and an end date, as emergencies do (Art 13). The force itself cannot decide to use it.
- **G22. Outside commitments (rows 94, 95b).** A community adopting the Charter states which international rights instruments it also accepts. It reads the Charter so as never to give less protection than those instruments. Treaties are consent instruments: public, specific, and with a way out (Art 2.2–3).

**Refinements (not counted as gaps).** R1: define "broad consent" for amendment (Art 14.2) as an Option, such as a supermajority, double majority or deliberative jury plus vote. R2: define "major decision" in Art 8.2 with a threshold Option. R3: add a reputation and identity clause to Art 1 to cover deepfakes and impersonation.

---

## 5. Civ2+ topics: covered by the CC, generally absent from national constitutions

These are areas the CC addresses that national constitutions coded by CCP rarely or never treat at constitutional level. Some exist in statutes or a few constitutions, noted in brackets. That claim rests on general knowledge, not on a CCP query run this session.

1. **Minds of many kinds.** The standing of non-born minds is treated as an open question: not assumed, and not ruled out (Art 10.1–2).
2. **Falsifiable claims about minds.** Claims about what a non-human mind is or experiences must come with disproof tests and open review (Art 10.3).
3. **No crowns for machines.** Machines and companies are named alongside persons as barred from unreviewable power (Art 3.1, Art 10.5).
4. **Machine identifiability and deployer accountability.** Systems must disclose that they are machines, and are answerable through those who deploy them (Art 10.4). [Some statutes, e.g. the EU AI Act; not constitutional.]
5. **Experimental limited standing for non-human minds**, reviewed at fixed intervals (Art 10 Options).
6. **Revocable, purpose-specific consent as the basis of authority.** Consent can be withdrawn and records taken along (Art 2.1–3). [Data portability exists in GDPR, a statute.]
7. **Renewable collective consent** for shared goods like roads, rivers and currencies, asked again at set intervals (Art 2.4).
8. **Guardian for future generations** with power to delay decisions (Art 8.3). [Hungary had a future-generations ombudsman; Wales has a statutory commissioner. Rare in constitutions.]
9. **Statement of intergenerational impact and cost of reversal** required for every major decision (Art 8.2).
10. **Digital commons** named alongside water and language, and public-benefit software built with public money stays open (Art 9.1, 9.4).
11. **Commons care in proportion to use** (Art 9.3).
12. **Automated decisions** must be explainable, open to human review, and reversible (Art 11.2). [GDPR Art 22 is a statute.]
13. **No forced technology** to get essential public services (Art 11.3).
14. **Open pre-deployment testing and a stop mechanism** for systems that could cause wide harm (Art 11.4).
15. **A surveillance gradient running from the powerful to the citizen.** Power is watched more than people, and any watching of a person has an end date (Art 4.1, 4.3).
16. **Decision receipts** recording who decided, on what evidence, by what rule, with what result (Art 4.2).
17. **Truthfulness with confidence levels.** Public claims show evidence and degree of confidence, and admitting error is protected (Art 5.2–3).
18. **Review that scales with power, and no self-chosen reviewers** (Art 3.3–4).
19. **Emergency renewal by a different body** from the one that declared it (Art 13.2).
20. **Experimental amendment and forks.** Changes are piloted small first, forks are welcome, and good ideas from forks may return (Art 14.2, 14.4).
21. **Opt-in, partial, piloted adoption** with a success measure set in advance, a way back out, and public reporting of shortfalls (Art 15).
22. **Disagreement framed as a contribution**, and **plain language as a duty** (Art 6.2, 6.4).
23. **Restorative ordering of remedies**: repair, then prevention, then punishment (Art 12.3).

---

## 6. Sources

**Comparative Constitutions Project / Constitute (fetched or searched 2026-12-20)**
- Constitute topics index (JS-rendered; empty in fetch): https://constituteproject.org/topics?lang=en
- About Constitute ("300+ topics"): https://constituteproject.org/content/about
- CCP site ("300+ tagged constitutional topics"): https://comparativeconstitutionsproject.org/?p=1123
- Group pages: https://constituteproject.org/topics/rights_and_duties · https://www.constituteproject.org/topics/executive?lang=en · https://www.constituteproject.org/topics/legislature · https://www.constituteproject.org/topics/regulation_and_oversight · https://www.constituteproject.org/topics/international_law · https://www.constituteproject.org/topics/Basic_Principles
- Subgroup pages: https://www.constituteproject.org/topics/Civil_and_Political_Rights · https://www.constituteproject.org/topics/Physical_Integrity_Rights · https://constituteproject.org/topics/Minority_Rights · https://www.constituteproject.org/topics/Citizen_Duties · https://www.constituteproject.org/topics/General_Duties · https://www.constituteproject.org/topics/Structure_of_the_Executive · https://www.constituteproject.org/topics/Judicial_Autonomy_and_Power · https://www.constituteproject.org/topics/Electoral_Rules_and_Regulations · https://constituteproject.org/topics/Suffrage_and_Turnout · https://www.constituteproject.org/topics/Explicit_References_to_Int_Law
- Topic pages used for category labels: https://www.constituteproject.org/topics/dignity · https://www.constituteproject.org/topics/intlaw · https://constituteproject.org/topics/bank · https://constituteproject.org/topics/legini · https://constituteproject.org/topics/amend · https://constituteproject.org/topics/lang · https://constituteproject.org/topics/offrel · https://constituteproject.org/topics/levjud?lang=en · https://constituteproject.org/topics/telecom · https://www.constituteproject.org/topics/econplan · https://constituteproject.org/topics/region?lang=en · https://constituteproject.org/topics/ecom · https://www.constituteproject.org/topics/em?lang=en · https://constituteproject.org/topics/sub · https://www.constituteproject.org/topics/illsub · https://constituteproject.org/topics/conright?lang=en · https://constituteproject.org/topics/health?lang=en
- Not retrievable: Amend project topic glossary (https://amendmentsproject.org/topics, list not rendered; https://amend.digitalhumanities.fas.harvard.edu/topics, robots.txt unreachable).

**Cognocarta Consenti**
- Part I: The Charter, Edition 0.1 (December 2026): https://raw.githubusercontent.com/CoCivium/CognocartaConsenti/main/manuscript/PART_I_THE_CHARTER.md
