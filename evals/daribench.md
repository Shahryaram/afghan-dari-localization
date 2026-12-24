# DariBench Plan

Question: How well do AI models actually write Afghan Dari?

## Tasks

1. Localize Iranian Persian research text for Afghanistan.
2. Translate English into Afghan Dari.
3. Edit Dari drafts for vocabulary/register/orthography.
4. Draft Dari from notes without inventing facts.
5. Research synthesis in Dari with citations.
6. Legal/admin close translation.
7. Cultural sensitivity and register choice.

## Scoring

- Accuracy and fact preservation.
- Afghan vocabulary and prohibited-term avoidance.
- Calendar/institution/locale correctness.
- Grammar: verb order, را, ezafe, tense/aspect, compound verbs.
- Register consistency.
- Orthography: ZWNJ, ی/ک, punctuation, digits.
- Uncertainty handling: `[VERIFY]` instead of invention.

Critical errors: invented facts/dates/prices/eligibility, reversed negation, wrong legal/medical/safety meaning, Iranian month names in Afghan output, prohibited terms in high-visibility text.

## Release path

Seed cases now; 100 cases next; expert/native-speaker review protocol; model comparison after review protocol is ready.
