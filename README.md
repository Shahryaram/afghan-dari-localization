# Dari Localization

Open resources for writing, editing, translating, and localizing text into natural Dari with AI tools.

Dari and Farsi are the same language. The formal written language is shared, and speakers understand each other. Differences appear mainly in spoken usage, vocabulary, and local terms, and they grow with geography: some regions understand each other very clearly, others less so. This project does not take a position in debates about naming. It focuses on practical usage: words and forms Afghan readers actually use. AI systems often default to Iranian Persian because training data and web resources lean Iranian. The result can be fluent Persian that still sounds foreign in Afghanistan: wrong terms, wrong calendar names, Tehran colloquial forms, Farhangestan coinages, register bleeding, and cultural assumptions that do not fit.

This project collects structured, reusable resources to close that gap.

## Why it matters

AI can help with education where schools, teachers, and materials are scarce, but only if the language is right. Output in Iranian Farsi can be fluent and still confuse Afghan students, children, and new readers. UNESCO/UNICEF reported in November 2026 that 53% of primary school-age children in Afghanistan remain outside formal general education. For many learners, clear Dari material is the only material. See `docs/why-dari-localization.md`.

## What this helps with

- Localizing Iranian Persian/Farsi research, articles, and AI output for Afghanistan.
- Translating English or other languages into natural Standard Kabul Dari.
- Editing Dari drafts for Afghan vocabulary, register, orthography, clarity, and cultural fit.
- Drafting Dari from notes, outlines, or briefs.
- Building platform-specific assistants for Claude, ChatGPT, Gemini, Perplexity, and generic LLM prompts.

## Start here

1. Read `PLAN.md` and `ACTION-PLAN.md` for the project plan, phases, research agenda, and enrichment priorities.
2. Use `prompts/core-instructions.md` as the core instruction block.
3. Attach or load the guides in `docs/`, glossaries in `data/glossaries/`, and `data/prohibited-iranian-terms.txt`.
4. Choose a platform adapter in `platforms/`.
5. Test outputs with `evals/` and log failures in `examples/`.

## Repository map

- `docs/` — main guide, clear-writing foundations, translation best practices.
- `data/` — contrastive lexicon, domain glossaries, prohibited Iranian terms.
- `prompts/` — core instructions plus copy-paste prompts: translation, localization, plain/formal/legal/technical writing, education, editing.
- `skills/` — importable skills: plain Dari writing, legal Dari plain, education Dari.
- `platforms/` — Claude Skill, ChatGPT GPT, Gemini Gem/Skill, Perplexity Space/Project, and generic prompt adapters.
- `research/` — research log, related initiatives, research agenda, source hierarchy, and open questions.
- `tools/` — prototype checker and future utilities.
- `catalog.json` — machine-readable resource catalog.
- `awesome-afghan-dari-resources.md` — curated related resources.
- `examples/` — before/after cases and failure patterns.
- `evals/` — test cases and scoring guidance.
- `phase-2-audio/` — later work on pronunciation, speech, and text-to-speech.

## Status

Phase 1 is text localization: differences, instructions, glossaries, examples, evaluations, and platform adapters.

Phase 2, later, is pronunciation/audio: Dari speech, text-to-speech, voiceover quality, and pronunciation resources.

Public since December 2026, early and improving in the open. See `ROADMAP.md`. License: CC BY 4.0 for docs/data, MIT for scripts/tools; see `LICENSE.md`.

## Contributing

Contributions are welcome, especially:

- Dari term evidence from real usage.
- Corrections to glossary rows with sources.
- Before/after localization examples.
- Platform adapter improvements.
- Evaluation cases that expose Iranian-Persian bias or translationese.
- Pronunciation/audio research for Phase 2.

See `CONTRIBUTING.md`.
