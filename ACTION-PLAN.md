# Action Plan to Enrich Afghan Dari Localization

Date: 2026-12-24
Basis: `research/related-initiatives.md`

## Positioning

Afghan Dari Localization should not compete as another generic Persian NLP list. Its edge is practical AI localization: Afghan Dari vocabulary, calendar, register, cultural sensitivity, glossaries, prohibited Iranian terms, platform instructions, examples, evaluations, and later pronunciation/audio.

Clear boundary: Afghan Dari, not Iranian Persian, not Moroccan Darija, not generic Farsi.

## Lessons from related repos

1. **Packaging wins adoption** — `persianskills` and `translate-book` show catalog metadata, skill folders, credits, license, docs, scripts, and tests.
2. **A tool beats docs alone** — `salsi`, `hazm`, `urduhack`, and Persian localization utilities show users return for checkers/normalizers.
3. **Curated lists attract contributors** — awesome Persian/Arabic/Indic catalogs show the value of an Afghan Dari resource catalog.
4. **Benchmarks create credibility** — PashtoBench and ParsiNLU show native-authored evals can define quality.
5. **Locale data needs structure** — CLDR shows dates, numbers, plurals, exemplars, keyboards, and contribution review should be structured.
6. **Community data needs rights** — Tatoeba and Living Dictionaries show consent, licensing, and contributor workflow must be explicit.
7. **Machine-readable data travels** — CSV now; JSON/SQLite/API later for apps, agents, and checkers.

## Priority plan

### P0 — Public-release foundation

- [ ] Choose license: proposed CC BY 4.0 for docs/data, MIT for scripts/tools. Maintainer decision needed.
- [ ] Add `CREDITS.md` and source attribution rules.
- [ ] Add `catalog.json` for guides, data, prompts, adapters, evals, tools.
- [ ] Privacy sweep: no personal history, emails, family details, private project names.
- [ ] Source sweep: every glossary row has source/status; uncertain rows stay `verify`.
- [ ] README upgrade: quick start by platform, example before/after, status, contribution path.

### P1 — Research enrichment

- [ ] Build a Dari textbook/resource bibliography: school textbooks, university materials, grammars, dictionaries, orthography guides, style guides, phrasebooks, children's books, public-information materials.
- [ ] Separate sources by authority: Afghan institutional, Afghan media/NGO, diaspora educational, Iranian contrast-only.
- [ ] Extract rules only with citation, page/section where possible, and confidence status.
- [ ] Identify gaps: conversational Kabul Dari, regional variation, legal/admin terms, health terms, education terms, technology terms, women's/girls' education language, disability/accessibility language.
- [ ] Create expert consultation plan: Dari editors, teachers, translators, journalists, NGO communication staff, linguists, NLP researchers, TTS/audio specialists.
- [ ] Expert review protocol: short packets, specific questions, paid/unpaid terms clear, consent for attribution, no private data shared.
- [ ] Maintain a decision log for disputed terms and style choices.

### P2 — Usefulness upgrades

- [ ] Awesome Afghan Dari resources page.
- [ ] Dari checker prototype: prohibited Iranian terms, Iranian month names, Arabic ی/ک, mixed digits, register mixing flags.
- [ ] JSON exports of glossaries.
- [ ] Platform test reports: Claude, ChatGPT, Gemini, Perplexity, generic.
- [ ] More before/after examples by domain: NGO, education, business, health, legal/admin, media.
- [ ] Glossary verification sprint: resolve `verify` rows first.

### P3 — DariBench evaluation

- [ ] Expand eval set to 100 cases: localize, translate, edit, draft, research, legal/admin, cultural sensitivity.
- [ ] Scoring rubric with critical errors.
- [ ] Run model comparisons and publish failure patterns, not hype.
- [ ] Add human review protocol for native speakers and experts.

### P4 — Data and tools

- [ ] SQLite release of glossaries/examples.
- [ ] Simple web checker or GitHub Pages demo.
- [ ] Dari date/number/text utilities.
- [ ] CLDR-style locale notes for fa-AF: months, digits, punctuation, exemplars, keyboard notes.
- [ ] API or package only after data quality is stable.

### P5 — Community and launch

- [ ] Contributor guide with evidence standard.
- [ ] Issue labels: terminology, example, eval, platform, source, textbook, expert-review, audio.
- [ ] Launch post in English and Dari.
- [ ] Invite reviewers: Dari editors, teachers, translators, NGO/media writers, NLP contributors.
- [ ] Public release only after P0 complete.

### Phase 2 — Pronunciation/audio

- [ ] Pronunciation guide: vowels, و/ق/غ, stress, formal vs spoken.
- [ ] TTS evaluation matrix.
- [ ] Voiceover script-prep workflow.
- [ ] Consent/rights template for recordings.
- [ ] Community audio only with explicit consent and license.

## Research agenda

### Textbooks and resources to find

- Afghan Ministry of Education Dari textbooks by grade.
- Kabul University and other Afghan university Dari/Persian materials.
- Academy of Sciences of Afghanistan dictionaries, orthography, terminology work.
- Dari grammars and learner materials: IAM, DLI/DLIFLC, university programs, diaspora schools.
- Afghan media style: BBC Dari, TOLOnews, Radio Azadi, Pajhwok, Ariana, Shamshad.
- NGO/public-information Dari: UNICEF, UNAMA, UNHCR, WHO, OCHA, AHF.
- Children's and literacy materials for clear simple Dari.
- Legal/admin Dari: laws, forms, court/admin templates, procurement documents.
- Health Dari: patient education, maternal/child health, disability/accessibility.
- Technology Dari: telecom, banking/mobile money, government digital services.

### Expert consultation

Expert types:

- Dari language editor / proofreader.
- Afghan schoolteacher or textbook author.
- Translator/localizer with NGO/media experience.
- Journalist or broadcaster.
- Linguist specializing in Persian varieties.
- NLP researcher for evaluation/data design.
- TTS/audio specialist for Phase 2.
- Legal/admin translator for high-risk terminology.

Consultation packet:

1. One-page project summary.
2. Specific questions only.
3. Sample glossary rows marked `verify`.
4. Before/after examples.
5. Decision options with maintainer recommendation.
6. Attribution/consent choice: named, anonymous, or internal only.
7. Compensation/credit terms agreed before work.

### Evidence standard

- Prefer Afghan usage over intuition.
- Record source, date, register, region if known, and confidence.
- Do not turn one person's preference into a universal rule.
- Keep disputed items visible with options and decision status.

## First implementation batch

Done in this batch:

- `ACTION-PLAN.md`
- `catalog.json`
- `CREDITS.md`
- `awesome-afghan-dari-resources.md`
- `tools/dari_checker.py`
- `evals/daribench.md`
- `research/research-agenda.md`

Next batch:

1. License decision.
2. README quick-start rewrite.
3. Textbook/resource bibliography sprint.
4. Expert consultation packet and reviewer list criteria.
5. Glossary `verify` row sprint.
6. Platform test reports.
7. JSON exports.
