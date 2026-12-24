# Project Plan

## Idea

Build a public, structured resource that helps people and AI systems produce natural Afghan Dari instead of generic or Iranian-leaning Persian.

The core claim is simple: Iranian Persian and Afghan Dari are the same broad language family and share much formal structure, but careful Afghan-facing writing needs Afghan vocabulary, institutions, calendar, register, orthography, cultural sensitivity, and some grammar-pattern choices.

## Phase 1: Text localization

### Goal

Gather the differences and turn them into instructions, data, examples, and platform adapters that major chatbots and LLMs can use.

### Workstreams

1. **Differences inventory**
   - Contrastive lexicon: Afghan Dari preferred terms vs Iranian forms to avoid.
   - Prohibited/coined Iranian terms list.
   - Calendar, institutions, education, health, NGO, business, technology, and everyday vocabulary.
   - Grammar and register differences that affect writing.
   - Orthography: ZWNJ, ی/ک, silent ه, digits, punctuation, RTL layout.

2. **Guides**
   - Main Afghan Dari writing/localization guide.
   - Clear-writing foundations.
   - Translation best practices: intention and localization by default; close control for contracts/high-stakes text.

3. **Platform adapters**
   - Claude: `SKILL.md` folder with frontmatter and references.
   - ChatGPT: Custom GPT instructions plus knowledge-file list and conversation starters.
   - Gemini: Gem/Skill instructions using persona, task, context, format, plus knowledge files.
   - Perplexity: Space/Project instructions with source priority and citation rules.
   - Generic: system prompt for other LLMs and agents.

4. **Examples and evaluations**
   - Before/after localization cases.
   - Failure taxonomy: Iranian vocabulary, calendar errors, register bleeding, passive calques, missing را, heavy ezafe chains, invented facts, cultural stereotypes.
   - Test set for editing, translation, drafting, and research localization.
   - Scoring: accuracy, Afghan vocabulary, terminology, fluency, register, locale conventions, formatting.

5. **Public-release readiness**
   - Remove personal/sensitive information.
   - Verify sources and mark uncertain rows.
   - Choose license for docs/data and any scripts.
   - Add contribution templates and review rules.
   - Publish only after privacy, source, and license review.

## Phase 2: Pronunciation and audio

Later work, separate from text localization:

- Dari pronunciation notes: vowels, و/ق/غ distinctions, stress, formal vs spoken forms.
- Text-to-speech evaluation: Iranian Persian voices vs Dari needs.
- Voiceover workflow: script preparation, pacing, sentence-by-sentence generation, review.
- Open datasets/models and licensing review.
- Community recordings only with consent and clear rights.

## First weeks

Week 1: repository structure, sanitized import, README, plan, contribution rules, platform adapters.
Week 2: glossary verification pass, source cleanup, examples, evaluation seed set.
Week 3: platform testing in Claude, ChatGPT, Gemini, Perplexity; log failures; revise instructions.
Week 4: public-release review: privacy, license, citations, contributor onboarding, launch notes.

## Success criteria

- A new user can download the repo and set up an Afghan Dari assistant in under 30 minutes.
- Outputs use Afghan terms/calendar/register consistently.
- Iranian research text can be localized without changing facts.
- Contributors can propose terms/examples with evidence and review status.
- Uncertain items stay marked instead of becoming false rules.
