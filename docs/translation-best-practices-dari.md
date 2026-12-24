# Translation Best Practices for Afghan Dari

Version: 1.0 supplement  
Date: 2026-11-28  
Status: preliminary training supplement for the Afghan Dari Localization project. Use with `afghan-dari-writing-guide.md`, `dari-clear-writing-foundations.md`, the glossaries, and `prohibited-iranian-terms.txt`.

## Core principle

Translate intention, meaning, function, and effect into natural Afghan Dari. Do not translate word by word unless the text type requires close formal control, such as a contract, legal filing, medical instruction, safety notice, or quoted definition. Even then, preserve legal or technical effect, not English word order.

the user's default: the intention should be conveyed and localized. The Dari should read as if it was written for Afghan readers, while facts, obligations, numbers, dates, names, and commitments remain exact.

## 1. First decision: what kind of translation is this?

Before translating, classify the job. The classification controls how free or close the translation may be.

| Type | Use when | Freedom level | Dari rule |
|---|---|---|---|
| Gist translation | Internal understanding only | High | Summarize meaning; mark as gist, not publishable |
| General translation | Emails, explanations, articles, guides | Medium | Natural Dari; preserve facts and tone |
| Localization | Websites, apps, public information, business content | Medium-high | Adapt dates, examples, formats, terms, and cultural references for Afghanistan |
| Transcreation | Marketing, slogans, social posts, creative copy | High | Recreate purpose, tone, and impact; do not invent claims |
| Technical translation | Manuals, product UI, procedures | Low-medium | Terminology consistency and step accuracy first |
| Legal/contract translation | Contracts, policies, court or compliance text | Low | Preserve legal effect, defined terms, modality, numbering, cross-references |
| Medical/safety translation | Health, emergency, safeguarding text | Low | Accuracy and comprehensibility; no softened warnings |
| Literary translation | Stories, memoir, poetry, dialogue | Medium-high | Preserve voice, imagery, rhythm, and cultural meaning |
| Audiovisual/subtitle translation | Video, captions, voiceover scripts | Medium | Fit timing, line length, register, and spoken naturalness |
| Machine translation post-editing | AI/MT draft exists | Depends on risk | Full post-edit for publishable/high-risk text; light post-edit only for low-risk internal text |

## 2. Translation brief: decide before drafting

Record these points before translating. If a point changes meaning and is unknown, ask the user or mark `[VERIFY]`.

- Source text and version.
- Purpose: inform, instruct, persuade, contract, teach, entertain, warn, invite, sell, or record.
- Audience: Afghan general public, officials, NGO staff, students, customers, children, diaspora, specialists.
- Target register: official, media, semi-formal, conversational Kabul, literary.
- Locale: Afghanistan/Dari by default; Iranian Persian only if the user explicitly asks for Iran.
- Risk level: low, medium, high, legal/medical/safety.
- Terminology: glossary to use, do-not-translate terms, prohibited Iranian terms.
- Protected content: names, numbers, dates, prices, deadlines, URLs, codes, legal defined terms.
- Format: Word, PDF, web, subtitles, UI strings, social caption, bilingual table.
- Review: who checks meaning, who checks Dari style, who approves final.

## 3. Main translation principles

### 3.1 Purpose governs choices

The purpose of the target text guides terminology, register, sentence length, and adaptation. A safety notice, a contract clause, a school lesson, and an Instagram caption should not be translated with the same freedom.

### 3.2 Meaning before form

Translate the message unit, not the isolated word. Identify actor, action, object, condition, time, place, reason, result, and exception. Rebuild those units in Dari order.

### 3.3 Naturalness is a quality requirement

A translation that is technically defensible but sounds like English in Dari words is not finished. Read it as Afghan Dari prose. If a native reader would pause to decode the sentence, rewrite it.

### 3.4 Accuracy includes omissions and additions

Do not omit conditions, negations, deadlines, exceptions, or uncertainty. Do not add benefits, promises, cultural claims, prices, contacts, or explanations that the source does not support.

### 3.5 Consistency is part of meaning

Use one approved term for one concept in a document. Synonym variation may look elegant in English but can create legal, technical, or instructional ambiguity in Dari.

### 3.6 Preserve ambiguity only when it matters

If the source is ambiguous and the ambiguity affects rights, safety, money, eligibility, or interpretation, preserve or flag it. If the ambiguity is only English style, resolve it in clear Dari.

### 3.7 Localize the frame, not the facts

Adapt examples, date formats, units, forms of address, and cultural references when the brief allows. Do not change the underlying fact, obligation, price, date, or claim.

## 4. Dari-specific translation moves

### 4.1 Rebuild English SVO into Dari verb-final order

English: “We received the contract yesterday.”  
Dari: ما قرارداد را دیروز دریافت کردیم.

Find the verb last. Do not leave English order in place.

### 4.2 Control را

Use را for definite/specific direct objects. Check English “the,” names, possessives, demonstratives, and prior context. Do not add را to every object.

### 4.3 Break ezafe chains

Long English noun stacks become heavy Dari ezafe chains. Split them into a noun phrase plus clause.

Weak pattern: چارچوب مداخله معیشت پایدار مبتنی بر جامعه  
Clearer: چارچوبی که از معیشت پایدار در سطح جامعه حمایت می‌کند

### 4.4 Convert passive by responsibility

If the actor is known and responsibility matters, use active Dari.

English: “The report was reviewed by the team.”  
Dari: تیم گزارش را بررسی کرد.

Use passive when the actor is unknown, unimportant, or deliberately omitted: در بسته شد.

### 4.5 Handle progressive aspect in Afghan Dari

Do not default to Iranian دارم می‌خوانم. Afghan Dari normally uses می‌خوانم for present/ongoing, with حالا/همین حالا when needed. Conversational روان patterns belong only in spoken register.

### 4.6 Choose شما/تو by relationship

Use شما for polite singular/plural in formal and semi-formal text. Use تو only for intimate, child-directed, quoted, or explicitly informal contexts. Do not mix شما and تو for the same reader.

### 4.7 Use Afghan terminology

Use the project glossaries. Avoid terms in `prohibited-iranian-terms.txt`. Prefer established Afghan usage and English loanwords used in Afghanistan for modern/technical concepts: کمپیوتر، سافت‌ویر، انترنت، موبایل، ایمیل، اپلیکیشن.

### 4.8 Dates, numbers, money, and units

- Use Afghan Solar Hijri month names for Afghan dates.
- Verify official date conversions by year; do not approximate deadlines.
- Keep one digit style per document.
- Keep amounts, currencies, units, phone numbers, codes, and URLs exact unless the brief requires conversion.
- If converting units or currency, show the basis and keep the original value when accuracy matters.

### 4.9 Names, titles, and institutions

- Keep proper names accurate; transliterate consistently.
- Do not invent institutional status, registration, titles, or official names.
- Use Afghan institutional terms where verified: شاروالی، ولایت، ولسوالی، تذکره، پوهنتون، شفاخانه.
- Record exceptions when an Afghan institution uses a different official name.

## 5. Idioms, metaphors, humor, and culture-bound items

Use this order:

1. Natural Dari idiom with similar meaning and effect.
2. Dari idiom with similar meaning but different image.
3. Plain paraphrase.
4. Preserve the source image only when the image itself matters, with a brief explanation if needed.
5. Omit only when the item is decorative, untranslatable in context, and omission does not change meaning or tone.

Rules:

- Do not translate idioms word by word in instructions, legal, medical, safety, or business text.
- Religious expressions should sound natural, not decorative. Use ان‌شاءالله، با احترام، خدا حافظ only where an Afghan writer would use them.
- Do not turn cultural tendencies into universal claims about all Afghans.
- For humor, preserve the function first: teasing, warmth, irony, or relief. If the joke cannot work in Dari, replace it with a plain warm sentence rather than a confusing literal joke.
- For proverbs, use a recognized Dari proverb only when meaning and register fit. Otherwise paraphrase.

## 6. Legal and contract translation

Legal translation is a special discipline. The goal is legal effect in the target context, not surface similarity.

Rules:

- Identify governing law, jurisdiction, document purpose, and whether the translation will be signed, filed, or used for information only.
- Preserve defined terms exactly as defined. Translate each defined term once, record it, and use it consistently.
- Preserve modality: must/shall, may, should, will, and negations must keep their force.
- Preserve numbering, headings, cross-references, annexes, schedules, signature blocks, and defined-term capitalization or marking where relevant.
- Do not resolve negotiated ambiguity silently. Flag it.
- Do not add explanations inside the operative text unless the brief allows translator notes.
- Research legal concepts that have no direct equivalent. Use a functional equivalent, borrowing plus explanation, or a query note according to risk.
- Final QA must compare source and target for omissions, numbers, dates, names, clause numbers, references, and formatting.
- For high-stakes legal text, AI output is a draft until the maintainer or a qualified legal reviewer approves it.

## 7. Technical, medical, safety, and instructional translation

- Use approved terminology and one term per concept.
- Keep steps in order. Number steps when sequence matters.
- Put warnings before the action they guard.
- Do not soften “must,” “do not,” “only,” “before,” “after,” dosage, eligibility, or deadlines.
- Explain unavoidable technical terms once, in plain Dari, then use the term consistently.
- Keep UI strings short, but do not shorten them into ambiguity.
- Test rendered RTL layout: placeholders, numbers, brackets, punctuation, and line breaks.

## 8. Marketing and transcreation

- Recreate the intended effect: trust, clarity, warmth, urgency, or invitation.
- Do not invent prices, discounts, scarcity, deadlines, results, warranties, contact details, or availability.
- Replace culture-bound examples only when the replacement is truthful for the user's offer.
- Keep claims modest and verifiable. Afghan readers should not need to decode imported marketing idioms.
- A slogan may change wording completely if the promise stays true and the maintainer approves the claim.

## 9. Literary and memoir translation

- Preserve voice, point of view, emotional temperature, and scene order.
- Keep concrete details concrete. Do not replace a specific Afghan object, food, place, or custom with a generic equivalent unless clarity requires it.
- Dialogue may use conversational Dari; narration should stay in the chosen narrative register.
- Do not add dialogue, motives, precautions, or details that the maintainer has not supplied.
- If a metaphor carries the theme, preserve or recreate its image carefully rather than flattening it into explanation.

## 10. Workflow

1. **Brief:** purpose, audience, register, risk, glossary, protected content, format, reviewer.
2. **Source analysis:** read the whole source; mark ambiguity, idioms, defined terms, numbers, names, and culture-bound items.
3. **Terminology pass:** extract key terms; assign Dari equivalents; mark do-not-translate and prohibited terms.
4. **Draft:** translate meaning units into natural Dari.
5. **Bilingual revision:** compare source and target for accuracy, omissions, additions, modality, numbers, dates, and terms.
6. **Monolingual Dari review:** read only the Dari for naturalness, register, cohesion, and clarity.
7. **Proof/render check:** spelling, ZWNJ, ی/ک, punctuation, digits, RTL layout, headings, tables, links, placeholders.
8. **Query log:** list unresolved ambiguities and decisions for the user.
9. **Final approval:** high-risk, legal, medical, safety, financial, and publishable texts need the user's approval of the exact final text.

## 11. Quality assessment

Classify errors by type and severity.

| Category | Check |
|---|---|
| Accuracy | Mistranslation, omission, addition, untranslated required text |
| Terminology | Wrong term, inconsistent term, glossary violation, prohibited Iranian term |
| Fluency | Grammar, spelling, punctuation, awkward phrasing |
| Style/register | Wrong formality, mixed شما/تو, bureaucratic or slang intrusion |
| Locale conventions | Dates, numbers, currency, units, names, Afghan institutional terms |
| Design/format | RTL rendering, placeholders, tags, headings, tables, line breaks |

Severity:

- **Critical:** changes legal/safety/financial meaning, reverses negation, wrong date/amount/eligibility, invented claim.
- **Major:** confuses the reader, wrong term, register failure, missing condition.
- **Minor:** awkward wording, small punctuation or spacing issue, non-blocking style slip.
- **Neutral:** preference note or query, not an error.

A publishable Dari translation should have no critical or major errors. High-risk text needs full bilingual revision, not sampling.

## 12. AI-specific instructions

When an AI model translates for the user:

- Treat “Farsi/Persian” as Afghan Dari unless the maintainer says Iranian Persian.
- Use the project glossaries and prohibited-terms list.
- State the translation type when it matters: general, localization, transcreation, legal, technical, literary, gist.
- Preserve facts exactly. Mark uncertainty instead of inventing.
- Do not output a literal draft and call it finished.
- For legal/medical/safety/financial text, present the draft as needing review unless the user has approved the exact final.
- Keep a short query list for ambiguous source points instead of hiding them in fluent Dari.
- After drafting, run the QA checklist in `dari-clear-writing-foundations.md`.

## 13. Quick decision rules

- If the reader must act, translate for action clarity.
- If the text creates rights or duties, translate for legal effect.
- If the text sells or invites, transcreate the effect but keep claims true.
- If the text teaches, translate for comprehension and sequence.
- If the text tells a story, preserve voice and concrete detail.
- If the source is ambiguous and the stakes are high, flag it.
- If a Dari sentence sounds translated, rewrite it.
- If a term is in the prohibited list, replace it with Afghan usage or an established loanword.

## 14. Source base used for this supplement

- Dynamic equivalence and skopos: meaning/effect and purpose guide translation choices. https://breathecarolinas.org/pdf/uZ2PN9G1PAGA/translation_techniques_revisited_a_dynamic_and
- Translation, localisation, and transcreation distinctions: translation conveys meaning; localisation adapts cultural/functional/regional expectations; transcreation recreates purpose, tone, and impact. https://www.ciol.org.uk/translation-localisation-transcreation
- ISO 17100 process discipline: qualified translator, independent revision against the source, terminology handling, project management, and verification. https://bttranslations.com/guides/iso-17100-explained
- Legal translation: preserve legal effect, defined terms, modality, cross-references, and jurisdiction-specific function. https://lenguae.com/how-to-translate-legal-contracts/
- Translation brief practice: audience, purpose, locale, terminology, protected content, format, review, and decision-maker. https://www.stepes.com/resources/translation-guides/translation-brief/
- English-Persian cultural translation research: literal translation often fails with idioms, humor, religious references, and sociocultural norms; strategies include domestication, foreignization, metaphorical substitution, explanatory notes, and contextual reinterpretation. https://eijh.modares.ac.ir/article_29642_d286a917bfa85c1f2c139e704417d295.pdf
- Idiom strategies: similar meaning/form, similar meaning/different form, paraphrase, and omission as a last resort. https://apuntesuniversitarios.upeu.edu.pe/index.php/revapuntes/article/download/764/800
- MQM-style quality categories: accuracy, fluency, terminology, style, locale conventions, and severity weighting. https://www.translia.com/en/insights/how-to-evaluate-ai-translation-quality/
