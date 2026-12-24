# Foundations of Clear Writing in Afghan Dari

Version: 1.0 supplement  
Date: 2026-11-28  
Status: preliminary training supplement for the Afghan Dari Localization project. Use with `afghan-dari-writing-guide.md`, the glossaries, and `prohibited-iranian-terms.txt`.

## Purpose

This supplement teaches an AI model how to write clear Afghan Dari, not only which words to choose. It covers the shared Persian grammar base, the Afghan Dari differences that matter in writing, register control, sentence and paragraph structure, translation from English, and quality checks.

Core rule: write Standard Kabul Dari for Afghanistan. Formal written Dari shares much grammar with formal Iranian Persian, but vocabulary, calendar names, some verb patterns, pronunciation-linked spelling choices, and institutional usage differ. Do not treat Dari as Iranian Persian with a few word swaps.

## 1. The Dari writing base

- Dari is written right to left in the Persian alphabet, with Persian letters پ، چ، ژ، گ.
- Short vowels are usually not written. The reader supplies them from context, so ambiguous words need context, examples, or a clearer synonym.
- There is no grammatical gender. او can mean he or she; do not add gendered pronouns or endings from English.
- There is no definite article like English “the.” Definiteness is shown by context, demonstratives (این، آن), possessive/ezafe structure, plural ها in some contexts, and را for definite/specific direct objects.
- Subject pronouns are often optional because verb endings show person and number. Keep the pronoun when contrast, emphasis, or clarity needs it.
- Formal writing is based on the written standard. Spoken Kabul Dari has reduced forms and different endings; do not mix spoken reductions into formal prose unless the requested register is conversational.

## 2. Sentence architecture

### 2.1 Verb-final order

Dari normally places the verb at or near the end of the clause: subject/object material first, verb last.

- Preferred: مریم کتاب می‌خواند. “Maryam reads/is reading a book.”
- Translation rule: do not copy English SVO order. Find the actor, object, time/place phrases, and verb; rebuild the Dari clause around the final verb.
- Word order is flexible for topic and emphasis, but flexibility is not randomness. Keep related words close enough that the reader can track who does what.

### 2.2 Ezafe: noun + modifier

Adjectives and possessors usually follow the noun and link by ezafe, often unwritten after consonants and written with ی/ٔ after vowels in careful text.

- کتابِ احمد = Ahmad's book.
- گزارشِ سالانه = annual report.
- خانهٔ بزرگ = big house.
- Avoid long ezafe chains in clear writing. If three or more ezafe links stack up, split the phrase or turn part of it into a clause.

### 2.3 را: definite/specific direct object

Use را after a definite or specific direct object.

- کتاب را خواندم. = I read the book.
- کتاب خواندم. = I read a book / I read books, depending on context.
- In translation, check whether English “the,” a name, a possessive, or prior context makes the object specific. If yes, را is usually needed.
- Afghan Dari also preserves older dative-like uses of را in some speech, such as مرا گفت (“said to me”), but formal clear writing should normally use به من گفت unless quoting speech or using a recognized idiom.

### 2.4 Prepositions and postpositional clarity

Dari uses prepositions before noun phrases: در، به، از، با، برای، تا، روی، زیر، پیش، پس.

- Keep the preposition with its noun phrase.
- Avoid Iranian colloquial تو for “in/inside” in Afghan writing; use در.
- با is correct in formal writing. Colloquial Afghan کتی/همراه forms belong only in conversational examples.
- Do not use Iranian inflected preposition forms such as بهت، ازش، باهشون in Afghan Dari output.

### 2.5 Questions

- Yes/no questions can be formed by intonation in speech and ؟ in writing; آیا may be used in formal written questions.
- Question words include کی، چه، کجا، چرا، چطور، چند، کدام، چه وقت.
- In instructions and forms, make questions direct and answerable. Do not hide a required action inside a vague question.

### 2.6 Negation

- Present/future negation normally uses نمی‌: نمی‌رود، نمی‌تواند.
- Past negation uses نـ: نرفت، نکرد.
- Negative commands normally use نـ in standard writing: نگویید، نروید. Afghan speech also has مـ negative imperatives in some usage (مگو), but standard clear writing should prefer نـ unless the user asks for spoken style.
- Avoid double negatives unless the Dari idiom truly requires them.

## 3. Verbs: tense, aspect, mood

### 3.1 Two stems

Most verbs have a past stem and a present stem. Learn or verify both before conjugating.

- رفتن: past رفت، present رو.
- خواندن: past خواند، present خوان.
- کردن: past کرد، present کن.
- شدن: past شد، present شو.
- بودن: present forms استم، استی، است، استیم، استید، استند; past بود.

### 3.2 Present and ongoing action

- می‌ + present stem + ending covers present and often ongoing action: کتاب می‌خوانم can mean “I read” or “I am reading.”
- Do not import the Iranian داشتن progressive as the Afghan default: avoid دارم کتاب می‌خوانم for Afghan Dari. Use همین حالا کتاب می‌خوانم when ongoing action must be explicit.
- Conversational Afghan ongoing patterns include past participle + روان + بودن: درس خوانده روان است. Use only in conversational register or quoted speech.

### 3.3 Past forms

- Simple past: خواندم، خواندی، خواند.
- Past continuous/habitual: می‌خواندم.
- Present perfect: خوانده‌ام، خوانده‌ای، خوانده است.
- Past perfect: خوانده بودم.
- In clear writing, choose the simplest tense that preserves time and completion. Do not copy English perfect/progressive forms mechanically.

### 3.4 Subjunctive and obligation

Use subjunctive after verbs and expressions of wanting, needing, possibility, purpose, and obligation.

- می‌خواهم بروم. = I want to go.
- باید بروم. = I must go.
- لازم است فورم را بفرستید. = You need to send the form.
- Afghan ability often prefers past participle + توانستن for general/circumstantial ability: خوانده می‌توانم. The subjunctive pattern می‌توانم بخوانم also exists and may lean toward possibility in some usage. For clear formal writing, choose the pattern that matches meaning and keep it consistent.

### 3.5 Compound verbs

Persian/Dari uses many compound verbs: a noun/adjective + light verb such as کردن، شدن، دادن، گرفتن، آوردن، بردن.

- تصمیم گرفتن = to decide.
- کمک کردن = to help.
- شروع شدن = to begin.
- تغییر دادن = to change something.
- تغییر کردن = to change.
- In translation, prefer a natural compound verb over a literal English verb calque.

### 3.6 Passive and actor clarity

Passive uses past participle + شدن: نوشته شد، بررسی شد.

- Use passive when the actor is unknown, unimportant, or deliberately not named: در بسته شد.
- Prefer active when the actor is known and responsibility matters: تیم گزارش را بررسی کرد.
- توسط is not banned, but use it only when the passive frame is clearer than making the actor the subject.
- In public information, name the responsible actor when safety, eligibility, deadlines, or complaints depend on it.

## 4. Pronouns, politeness, and address

- من = I; تو = you singular informal; او = he/she/it; ما = we; شما = you plural and polite singular; آن‌ها = they.
- Use شما with plural verb forms for polite singular and plural address in formal and semi-formal writing: شما می‌روید، لطفاً بفرستید.
- Use ایشان for respected third-person reference where register requires it.
- Use titles carefully: محترم، جناب، خانم، آقا. Institutional protocol overrides generic habits.
- Conversational Kabul polite forms may use spoken endings such as کنین، دارین، بزنین in dialogue. Do not mix them into official prose.
- Avoid Iranian spoken contractions in Afghan written Dari: می‌ریم، می‌خوام، بشه، داره as casual contractions.

## 5. Nouns, plurals, adjectives, and numbers

- Plural suffix ها is common: کتاب‌ها، خانه‌ها. Animate/formal plurals may use ان/گان/یان: دوستان، ستارگان، شرکت‌کنندگان.
- Arabic broken plurals occur in formal vocabulary, but clear writing should prefer the form Afghan readers recognize. Do not choose an obscure Arabic plural only to sound formal.
- Adjectives follow nouns with ezafe: کتاب خوب، گزارش مهم.
- Comparative/superlative: بزرگ‌تر، بزرگ‌ترین. Use ZWNJ where standard.
- Numbers: decide one digit style per document. Persian digits ۰۱۲۳۴۵۶۷۸۹ read left to right inside RTL text. Do not mix digit systems in one table.
- Dates: use Afghan Solar Hijri month names for Afghanistan: حمل، ثور، جوزا، سرطان، اسد، سنبله، میزان، عقرب، قوس، جدی، دلو، حوت. Do not use Iranian month names for Afghan dates.
- For official dates, verify year-specific conversion. Do not convert Gregorian to Solar Hijri by approximation when a deadline or legal date matters.

## 6. Register control

Choose the register before drafting. A register error can make correct grammar still sound wrong.

| Register | Use for | Dari markers |
|---|---|---|
| Official / administrative | Government, NGO, legal, HR, proposals | شما forms, precise terms, complete sentences, restrained tone, no slang |
| Media / journalistic | News, reports, press releases, explainers | Clear factual sentences, Afghan media vocabulary, minimal ornament |
| Semi-formal / educational & business | Websites, guides, training, newsletters | Clear warm wording, short sentences, practical examples |
| Conversational Kabul | Dialogue, social posts, quoted speech | Spoken endings and everyday words only when requested; mark as conversational |

Rules:

- Keep one register through a document unless a quoted voice changes it.
- Formal does not mean inflated. Prefer است over می‌باشد in clear prose unless the institutional style requires می‌باشد.
- Warmth comes from clarity, respectful address, and concrete help, not from excessive flattery.
- Do not soften deadlines, eligibility, safety instructions, prices, or legal duties until they become unclear.

## 7. Clear sentence writing

- One main idea per sentence. Split a sentence when it carries two actions, two conditions, or a long exception.
- Keep subject, object, and verb traceable. Because the verb comes late, avoid long material between the subject and the object unless the structure stays clear.
- Put conditions before the action when the reader must check them first: اگر فورم تکمیل است، آن را بفرستید.
- Put exceptions after the main rule, clearly marked: این کمک برای خانواده‌های واجد شرایط است؛ خانواده‌های خارج از این فهرست شامل نمی‌شوند.
- Replace hidden verbs with real verbs: برنامه را مدیریت می‌کنیم, not مسئول مدیریت برنامه هستیم, when direct action is meant.
- Replace noun stacks with clauses. English “community-based sustainable livelihood intervention framework” should become a Dari sentence about a framework/program that supports sustainable livelihoods at community level.
- Avoid idioms in instructions, legal/medical/safety text, and translation source text. Use idioms only when the Dari idiom is natural and the meaning is unmistakable.

## 8. Paragraph and document structure

- Start with the main point or required action. Details follow.
- One paragraph, one topic. Use a topic sentence, then evidence, example, or steps.
- Use headings that tell the reader what the section does. In Dari-only documents, heading numbers come first from the right.
- Use lists for steps, eligibility conditions, documents needed, and parallel items. Number steps when order matters.
- Use tables only when comparison is easier in rows/columns. In Dari-only tables, put the subject/term column first on the right.
- Keep headings, lists, and tables consistent. Do not bold random phrases as a substitute for structure.
- End instructions with the next action, deadline, contact route, or result the reader should expect, if those facts are verified.

## 9. Cohesion: connecting sentences

Use connectors to show logic, not to decorate.

- Addition: همچنان، همچنین، علاوه بر این.
- Contrast: اما، ولی، با این حال.
- Cause: زیرا، چون، به دلیل.
- Result: بنابراین، در نتیجه.
- Sequence: اول، بعد، سپس، در پایان.
- Condition: اگر، در صورتی که.
- Example: برای مثال، مثلاً.
- Clarification: یعنی، به عبارت دیگر.

Avoid chaining many sentences with و when the logic is cause, contrast, or sequence. Name the relationship.

## 10. Translating from English into Dari

1. Identify purpose, audience, register, and required action before translating words.
2. Break English sentences into meaning units: actor, action, object, condition, time, place, exception.
3. Rebuild each unit in Dari order with the verb at the end.
4. Check را for definite/specific objects.
5. Check ezafe chains; split long chains.
6. Replace English passive with active when the actor is known and responsibility matters.
7. Replace English progressive with Dari present + time cue unless a conversational روان pattern is intended.
8. Replace idioms by meaning: natural Dari idiom first, similar Dari phrase second, plain paraphrase third.
9. Keep names, numbers, dates, prices, deadlines, and obligations exact. If a fact is missing, mark it for review; do not invent it.
10. Read the Dari aloud mentally. If the sentence sounds like English wearing Dari words, rewrite it.

## 11. Punctuation, script, and layout

- Use Persian ی (U+06CC) and ک (U+06A9), not Arabic ي and ك, except in quoted Arabic.
- Use ZWNJ for می‌/نمی‌ prefixes and standard suffix/compound joins: می‌رود، نمی‌تواند، کتاب‌ها، بزرگ‌تر.
- Do not insert ZWNJ mechanically into every compound. آشپزخانه is fully joined.
- Use Dari punctuation: ، ؟ ؛. No space before; one space after where needed.
- Keep English names, URLs, emails, codes, and numbers as LTR islands inside RTL text. Check final rendering in Word/PDF/web/phone.
- Use one digit style per document. Persian digits are U+06F0–U+06F9. Avoid mixing Persian, Arabic-Indic, and Western digits.
- Check silent ه forms: زندگی، نمایندگی، ستارگان، شرکت‌کنندگان in ordinary modern prose. Keep the Afghan official-orthography caveat in mind only when an institution requires it.

## 12. Common AI failure patterns to avoid

- Iranian vocabulary or Farhangestan coinages from `prohibited-iranian-terms.txt`.
- Iranian calendar months for Afghan dates.
- English word order copied into Dari.
- Missing را for definite objects, or را added to every object.
- Long ezafe chains copied from English noun stacks.
- Iranian داشتن progressive as the Afghan default.
- Passive calques with توسط when the actor is known.
- Tehran spoken contractions in formal Afghan prose.
- Arabic ي/ك, broken ZWNJ, mixed digits, punctuation jumping around LTR names/numbers.
- Fluent but invented facts: prices, deadlines, eligibility, contacts, citations, institutional status.
- Cultural stereotypes stated as universal Afghan rules.
- Register bleeding: official vocabulary in a friendly post, or spoken endings in a legal notice.

## 13. Pre-output QA checklist

Before delivering Dari text, check:

1. Audience and register are correct and consistent.
2. Every sentence has a clear actor/action or a justified passive.
3. Verb-final order sounds natural; English order is not copied.
4. را is used for definite/specific objects and not overused.
5. Ezafe chains are short and readable.
6. Tense/aspect matches meaning; Iranian progressive is not imported.
7. شما/tu address and titles fit the relationship.
8. Afghan terms are used; prohibited Iranian coinages are absent.
9. Dates use Afghan month names and verified conversions.
10. Numbers use one digit style; LTR islands render correctly.
11. ZWNJ, ی/ک, punctuation, and silent-ه forms are clean.
12. No invented facts, prices, deadlines, eligibility, contacts, or citations.
13. Headings/lists/tables follow Dari RTL order where the document is Dari-only.
14. The text can be read aloud without sounding like translated English.

## 14. Source base used for this supplement

- Persian Language Online, “Introduction to Afghan Persian Part 3 – Grammar”: Afghan grammar differs little from Iranian Persian in general, with key differences in progressive aspect, توانستن, را remnants, negative imperative, and prepositions. https://persianlanguageonline.com/introduction-to-afghan-persian-part-3-grammar/
- Learn Persian Online, “Dari vs Farsi: Key Differences with Examples”: written forms are almost identical; differences concentrate in pronunciation, everyday vocabulary, and informal grammar. https://www.learnpersianonline.com/dari/dari-vs-farsi/
- Cambridge Journal of the IPA, “Dari (Afghan Persian)”: Kabul Dari speech styles vary by formality; formal style is based on the written form. https://core-varnish-new.prod.aop.cambridge.org/core/services/aop-cambridge-core/content/view/E6FE187B387C9A3C2C2B79A3278BC697/S0025100315000390a.pdf/dari_afghan_persian.pdf
- IAM Language & Culture Programme resources: open Dari grammar, reading/writing workbook, and reading guide resources. https://www.iam-afghanistan.org/lcp/online-resources/
- Persian grammar summaries for SOV order, ezafe, را, pro-drop, compound verbs, subjunctive, passive with شدن, and relative clauses with که. https://library.plswa.org.au/digital/reference-books-adults/PersianGrammar.pdf?boxtype=pdf&
- Unicode CLDR Persian style notes for characters, digits, ezafe over he, and date patterns. https://cldr.unicode.org/translation/language-specific/persian
- Plain-language and global-writing guidance: short sentences, active voice, familiar words, headings/lists/tables, consistent terminology, and avoiding idioms for localization. https://www.archives.gov/open/plain-writing/10-principles.html ; https://learn.microsoft.com/fr-fr/style-guide/global-communications/writing-tips
