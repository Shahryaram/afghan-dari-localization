# Afghan Dari Localization & Writing Reference Guide

Version: 1.4 preliminary working draft  
Date: 2026-11-28  
Status: living reference, not final. Sections 1–10 received a first verification pass on 2026-11-28, the contrastive lexicon was expanded with register labels and examples, all four planned domain glossaries were built the same day, a prohibited Iranian coined-terms list was added, a clear-writing foundations supplement was added, a translation best-practices supplement was added, and copy-ready Gemini skill instructions were added. Rules marked `[VERIFY]` still need source checks or the user's decision before they are treated as settled.

## 0. Purpose and scope

This guide is for drafting, translating, transcreating, brainstorming, and editing Afghan Dari for Afghanistan-facing work. The target standard is Standard Kabul Dari (دری معیار کابل), used in Afghan administration, education, media, NGOs, business, and public information.

The guide is written mainly in English so AI models and human editors can follow the logic precisely. Dari examples are given in clean Dari. When the final product is Dari-only, convert layout to right-to-left rules in Section 3.6.

Core goal: produce Dari that sounds native to Afghan readers and needs minimal human editing, without inventing facts or flattening meaning.

## 1. How AI models should use this guide

### 1.1 Instruction hierarchy

- [HARD RULE] For the user's Afghanistan-facing work, treat casual references to “Farsi” or “Persian” as Afghan Dari unless the user explicitly asks for Iranian Persian or an Iran-specific audience.
- [HARD RULE] Preserve the source facts. Do not invent dates, titles, registration status, contacts, prices, institutional claims, quotations, or cultural details.
- [HARD RULE] Translate meaning and intent, not English word order. English is an information source, not a sentence template.
- [PREFERRED] Use this guide as a retrieval/style source: read the relevant section, apply the rule tags, then run the QA checklist before output.
- [VERIFY] If the target register, audience, institution, or date conversion is unclear and the choice changes meaning, ask the user or mark the uncertainty instead of guessing.

### 1.2 Short system-instruction snippet for other AI tools

Use this when a model cannot read the whole guide:

```text
Write in Standard Kabul Dari for Afghanistan. Avoid Iranian Farsi vocabulary, Iranian calendar months, Tehran slang, and Farhangestan neologisms. Prefer established Afghan terms and common English loanwords used in Afghanistan. Rebuild English meaning natively in Dari; do not copy English idioms, passive voice, or noun stacks. Use polite plural forms in formal and semi-formal text. Enforce Afghan orthography, ی/ک not ي/ك, correct ZWNJ, Afghan Solar Hijri months, and natural active Dari verbs. Preserve facts exactly; mark uncertainty instead of inventing details.
```

### 1.3 Why models struggle with Dari

1. **Iranian Farsi bias:** multilingual models often treat Persian as one block and are predominantly trained on Iranian webspace, so they default to Tehran vocabulary and Farhangestan coinages. Persian NLP resources are also skewed toward the Iranian standard.
2. **Translationese:** models copy English syntax, passive voice, idioms, and marketing phrases into Dari.
3. **Register bleeding:** models mix bureaucratic archaisms, Iranian casual forms, and Afghan spoken forms in one text.
4. **Orthographic inconsistency:** models misuse ZWNJ, silent ه suffixes, Arabic/Persian character variants, numerals, and RTL punctuation.
5. **Cultural/contextual blind spots:** models miss Afghan institutions, politeness norms, calendar usage, and everyday social phrasing.

### 1.4 Technical notes for improving model output

- Prompting and retrieval can steer a model, but they do not retrain it. Treat this guide as an external style memory that must be supplied, retrieved, or pasted into the working context.
- Keep rules atomic: one rule, one scope, one example, one counterexample, one status tag. Atomic rules are easier for models to retrieve and follow than long prose advice.
- Use tags consistently: `[HARD RULE]`, `[PREFERRED]`, `[AVOID]`, `[VERIFY]`.
- Build an evaluation set from real tasks: translation, editing, formal letters, captions, NGO text, website copy, and educational explanations. Score outputs for meaning, Afghan vocabulary purity, orthography, register, naturalness, cultural fit, and factual preservation.
- Log failures by cause, not only by surface error. Example: “شناسنامه used for تذکره” is an Iranian-vocabulary failure; “گزارش توسط تیم بررسی شد” is a passive-calque failure.
- Normalize text before judging it: Unicode NFC, ی/ک instead of ي/ك, preserved ZWNJ (U+200C), no tatweel unless intentionally used, and consistent numerals.
- Arabic-script tokenization can split words around ZWNJ and suffixes. Do not “fix” Dari by removing ZWNJ; correct ZWNJ is part of spelling and readability.
- Fine-tuning or dataset building needs high-quality Afghan Dari examples with source, register, domain, and correction notes. Do not train on unreviewed model output; that recycles the same Iranian-bias and translationese errors.

Verification note (2026-11-28): Section 1's core diagnosis is supported by recent Persian/Dari LLM evaluation work describing representational bias toward Iranian webspace and Iranian-standard resources, and by Persian script research showing that ZWNJ/space errors affect readability, correctness, and model behaviour. Sources: *One Language, Three of Its Voices* (https://aclanthology.org/2026.silkroadnlp-1.10.pdf); *PerSpaCor* (https://aclanthology.org/2025.ranlp-1.40.pdf).

### 1.5 Clear-writing supplement

Use `dari-clear-writing-foundations.md` with this guide when training or prompting an AI model. The supplement covers sentence architecture, ezafe, را, verb tense/aspect/mood, compound verbs, passive choice, register control, paragraph structure, cohesion, English-to-Dari translation workflow, punctuation/layout, failure patterns, and a pre-output QA checklist.

### 1.6 Translation best-practices supplement

Use `translation-best-practices-dari.md` when the task is translation. Default: convey intention and localize into natural Afghan Dari, not word-by-word rendering. Use close formal control only where the text type requires it, such as contracts, legal filings, medical/safety instructions, or quoted definitions; even then preserve legal/technical effect, defined terms, modality, and structure rather than English word order.

### 1.7 Copy-ready model instructions

Use `gemini-dari-skill-instructions.md` when the maintainer needs a compact instruction block for Gemini or another AI skill. It distills the hard rules for editing, translating, and drafting from scratch without embedding long word lists.

## 2. Baseline rules

- [HARD RULE] Language standard: Kabuli-based standard Dari. Verification note: Dari was named an official language in Article 16 of Afghanistan's 2004 constitution, and Kabuli Dari is described as the standard model used in administration and media. Use this as a linguistic standard for writing; do not cite the 2004 constitution as current law without checking the current legal context.
- [HARD RULE] Calendar: use Afghan Solar Hijri month names: حمل، ثور، جوزا، سرطان، اسد، سنبله، میزان، عقرب، قوس، جدی، دلو، حوت. Never use Iranian month names in Afghan-facing text.
- [PREFERRED] Loanwords: in technical, modern, and administrative contexts, prefer established loanwords used in Afghanistan, such as کمپیوتر، سافت‌ـویر، انترنت، موبایل، ایمیل، اپلیکیشن, over Iranian coinages such as رایانه، نرم‌افزار، پیام‌رسان, unless a formal literary equivalent is specifically needed. Verification note: Dari accepts many English technical terms with little change; Iranian everyday usage often has کامپیوتر, while رایانه is the coined equivalent to avoid in Afghan-facing tech text. `[VERIFY]` project spelling for سافت‌ـویر/سافتویر and similar terms.
- [PREFERRED] Politeness default: in professional, formal, and semi-formal content use شما and polite verb forms such as لطفاً، بفرمایید، ارسال نمایید. This is a project style rule for the user's work, not a claim that every Afghan text must use the same level of formality.
- [HARD RULE] Meaning over literal words: rebuild the idea in natural Dari. If a literal rendering sounds robotic, it is wrong even if each word is defensible.
- [PREFERRED] Prefer active Dari and compound verbs. Avoid English-style passive chains with توسط unless the agent is truly unknown or the institutional style requires it.
- [VERIFY] Numerals: decide by document type. Formal Dari prose often uses ۰۱۲۳۴۵۶۷۸۹; technical text, phone numbers, URLs, codes, and mixed English contexts often keep Western digits. Keep one policy per document.

## 3. Dari vs. Iranian Farsi: contrastive lexicon

### 3.1 Seed lexicon

| English concept | Afghan Dari preferred | Iranian Farsi avoid | Usage note |
|---|---|---|---|
| Hospital | شفاخانه | بیمارستان | Standard across Afghan registers. |
| Municipality | شاروالی | شهرداری | Official Afghan administrative term. |
| Street / road | سرک / جاده | خیابان | سرک is common Afghan usage for street/road; جاده also used. خیابان is debated and should not be labelled simply “Iranian” in explanatory text; for the user's Afghan-facing style prefer سرک/جاده unless quoting a name or literary context. |
| National ID card | تذکره | شناسنامه / کارت ملی | Official Afghan term; electronic ID: تذکرهٔ الکترونیکی. |
| Province | ولایت | استان | Essential for news, NGO, and government texts. |
| District | ولسوالی | شهرستان | Essential for news, NGO, and government texts. |
| Airport | میدان هوایی | فرودگاه | Standard in Afghan media and official writing. |
| School | مکتب | مدرسه | In Afghanistan, مدرسه often means religious school. |
| Notebook | کتابچه | دفترچه | Standard in education and office use. |
| Computer | کمپیوتر | رایانه / کامپیوتر | Established Afghan loanword preferred. Avoid رایانه in Afghan-facing tech text; کامپیوتر is the Iranian spelling/form. |
| Software | سافت‌ـویر | نرم‌افزار | Established loanword concept verified; spelling appears as سافت‌ـویر/سافتویر, so choose one project spelling and keep it consistent. |
| Car | موتر | ماشین | ماشین in Dari usually means a mechanical machine. |
| Passport | پاسپورت | گذرنامه | پاسپورت is the preferred Afghan everyday/official term. گذرنامه is formal and also appears in Afghan/Iranian usage, so do not treat it as an automatic error. |
| Police | پولیس | پلیس | Note Afghan spelling with و. |
| Procedure | طرزالعمل | دستورالعمل | طرزالعمل is confirmed in Afghan official procedure documents. دستورالعمل also appears in Afghan procurement/instruction documents, so choose by document type rather than banning it outright. |
| Policy / bylaw | لایحه | آیین‌نامه | لایحه/لوایح is confirmed in Afghan institutional usage. آیین‌نامه is not banned universally; verify the institution's own term. |
| University | پوهنتون | دانشگاه | پوهنتون is official/common in Afghanistan; دانشگاه is also used by some Afghan institutions, so record exceptions. |
| Student | محصل | دانشجو | محصل is common for university student; متعلم is used for school student. Verify by level and institution. |

Expansion target: 150–250 high-frequency terms across daily life, government/administration, education, healthcare, media, technology, and business. Store structured rows in `glossary-starter.csv` before merging polished tables here.

Expansion batch (2026-11-28): `glossary-starter.csv` now has 145 rows: 63 verified, 78 verified-nuance, and 4 verify. Added coverage includes everyday objects and food, transport, time and numbers, Gregorian month/country spellings, kinship and politeness formulas, common verbs/adjectives, government/HR terms, telecom/technology loanwords, and sensitivity notes such as افغان for a person vs افغانی for currency. High-value additions include بایسکل، طیاره، تشناب، کلکین، چوکی، لیفت، پیسه، تیل، بادنجان رومی، بادرنگ، ناک، صباح، کلان، خرد، چتل، مانده، گپ زدن، سیل کردن، یاد داشتن، خلاص کردن، تشکر، ماما، لالا، فامیل، جناب، انترنت، موبایل، ایمیل، اپلیکیشن، ویب‌سایت، والی، ولسوال، تشکیل، تخصیص، ترجمان، فورم، معلومات.

Register/example pass (2026-11-28): the CSV now has `register_labels`, `example_register`, and `example_sentence` columns. Labels use this controlled set: official, media, semi-formal, conversational, formal-written, everyday, spelling. Examples are short illustrative sentences in the labelled register; conversational examples use restrained Kabul speech until the maintainer sets the preferred depth. The four `verify` rows keep `[VERIFY]` inside their example sentences.

Verification status (2026-11-28): core seed terms شفاخانه، شاروالی، تذکره، ولایت، ولسوالی، میدان هوایی، مکتب، کتابچه، کمپیوتر، موتر، پولیس، پوهنتون، محصل and the calendar contrast are supported by Afghan institutional/media usage and Dari–Iranian terminology lists. Nuanced items are سرک/خیابان، پاسپورت/گذرنامه، طرزالعمل/دستورالعمل، لایحه/آیین‌نامه، پوهنتون/دانشگاه, and the exact spelling of سافت‌ویر/سافتویر. The four remaining `verify` rows are loanword spelling/register checks: تکت، جاکت، نکتای، بریک.

### 3.2 Calendar and date conversion

Afghan Solar Hijri months align approximately with Gregorian dates below. Exact conversion varies by year and must be checked for official deadlines.

| Afghan month | Approximate Gregorian span | Iranian month to avoid |
|---|---|---|
| حمل | Mar 21–Apr 20 | فروردین |
| ثور | Apr 21–May 21 | اردیبهشت |
| جوزا | May 22–Jun 21 | خرداد |
| سرطان | Jun 22–Jul 22 | تیر |
| اسد | Jul 23–Aug 22 | مرداد |
| سنبله | Aug 23–Sep 22 | شهریور |
| میزان | Sep 23–Oct 22 | مهر |
| عقرب | Oct 23–Nov 21 | آبان |
| قوس | Nov 22–Dec 21 | آذر |
| جدی | Dec 22–Jan 20 | دی |
| دلو | Jan 21–Feb 19 | بهمن |
| حوت | Feb 20–Mar 20 | اسفند |

### 3.3 False friends and Afghan everyday meanings

- [PREFERRED] نان means bread and can also mean food/meal in Afghan usage: نان خوردی؟ = “have you eaten?” For formal “meal” where clarity matters, غذا/خوراک remains safer.
- [PREFERRED] مقبول can mean pretty/beautiful in Afghan everyday usage; in formal or prescriptive usage it means accepted/approved. Avoid it where the ambiguity matters.
- [PREFERRED] سودا is confirmed in Dari dictionary usage as merchandise/groceries/bargain; it also has trade/passion/melancholy meanings in other contexts, so context decides.
- [PREFERRED] کاکا means paternal uncle in Afghan usage.
- [PREFERRED] جور means healthy/well in phrases such as جان تان جور است؟.
- [PREFERRED] تیار means ready/prepared in Afghan usage; compare خوراک تیار for fast/prepared food.

Register labels for these everyday meanings are now in `glossary-starter.csv`. `[VERIFY]` the maintainer should review conversational examples for preferred Kabul depth and regional/diaspora fit.

### 3.4 Verification sources for Sections 1–3

- LLM bias and Persian resources: *One Language, Three of Its Voices: Evaluating Multilingual LLMs Across Persian, Dari, and Tajiki* — https://aclanthology.org/2026.silkroadnlp-1.10.pdf
- ZWNJ/script hygiene: *PerSpaCor: Correcting Space and ZWNJ Errors in Persian Text with Transformer Models* — https://aclanthology.org/2025.ranlp-1.40.pdf
- Dari official status in the 2004 constitution: Article 16 — https://www.moj.gov.af/en/enforced-constitution-afghanistan
- Dari–Iranian terminology and calendar contrasts: Wiktionary appendix — https://en.wiktionary.org/wiki/Appendix:Terminology_differences_between_Dari_and_Iranian_Persian
- Afghan official procedure usage: Kabul Municipality طرزالعمل document — https://km.gov.af/files/%d8%b7%d8%b1%d8%b2%d8%a7%d9%84%d8%b9%d9%85%d9%84%20%d8%b5%d8%af%d9%88%d8%b1%20%d9%85%d8%ac%d9%88%d8%b2%20%d8%a8%d8%a7%20%d8%a7%db%8c%d8%b2%d8%a7%d8%af%20%d9%81%d8%b5%d9%84%20%d8%b4%d8%b4.pdf
- Technical loanwords: Afghan German Online/Qamus-e Kabir note on کمپیوتر and سافت‌ـویر — https://www.afghan-german.net/upload/Tahlilha_PDF/kabir_q_tashrehe_loghat_in_qka_9.pdf
- سودا as merchandise/groceries: Dari Practical Dictionary — https://dsal.uchicago.edu/cgi-bin/app/bulkin_query.py?page=223
- Lexicon expansion batch: Wiktionary terminology appendix — https://en.wiktionary.org/wiki/Appendix:Terminology_differences_between_Dari_and_Iranian_Persian ; Learn Persian Online Dari/Farsi comparison — https://www.learnpersianonline.com/dari/dari-vs-farsi/ ; Persian Language Online Afghan vocabulary — https://persianlanguageonline.com/introduction-to-afghan-persian-dari-part-2-vocabulary-and-expressions/ ; Etisalat Afghanistan Dari telecom usage — https://www.etisalat.af/index.php/fa/business-fa/product-services/mobile-broad-band

### 3.5 Prohibited Iranian coined terms

Use `prohibited-iranian-terms.txt` as a training and QA blocklist for Afghan Dari output. It contains 1,057 Iranian coined or Iranian-standard replacement terms drawn mainly from Farhangestan approved-term lists, especially computer/IT terms and the first general approved list. Do not use these terms in Afghan Dari content. Prefer established Afghan Dari usage, or the English loanword already used in Afghanistan for technology and modern concepts (for example کمپیوتر، سافت‌ویر، انترنت، موبایل، ایمیل، اپلیکیشن). Sensitive shared terms that Afghans may use in some institutions, such as دانشگاه, are not treated as automatic errors by this blocklist.

## 4. Orthography, typography, and script hygiene

### 4.1 Silent ه and suffixes

- [PREFERRED] Project default: with non-pronounced final ه (های بیان حرکت) before ی/ان, use joined forms without ه: زندگی، نمایندگی، بندگی، تشنگی، ستارگان، شرکت‌کنندگان. Avoid زنده‌گی، نماینده‌گی، ستاره‌گان in ordinary modern prose.
- [VERIFY] Afghan official-orthography caveat: sources report an older Afghan Ministry of Culture orthography writing زندگی as زنده گی, while also saying that orthography is little used in publications. Treat joined forms as the project default unless the maintainer or an institution requires the Afghan official variant.
- [PREFERRED] Do not apply the rule to pronounced final ه. Words such as مهوش، دهگان، مهتاب keep their established joined spelling.
- [PREFERRED] Keep ه with ZWNJ before plural ها where standard: خانه‌ها، برنامه‌ها.

### 4.2 ZWNJ

- [HARD RULE] Use ZWNJ (U+200C) for verbal prefixes: می‌رود، نمی‌تواند، می‌شود.
- [PREFERRED] Use ZWNJ with ها، های، تر، ترین and many compounds where standard: کتاب‌ها، خانه‌ها، بین‌المللی، بزرگ‌تر.
- [PREFERRED] Do not insert ZWNJ mechanically into every compound. Some compounds are fully joined, such as آشپزخانه; check the established spelling.
- [AVOID] Do not replace ZWNJ with a full space or remove it to make tokenization easier.

### 4.3 Character hygiene

- [HARD RULE] Use Persian ی (U+06CC) and ک (U+06A9), not Arabic ي (U+064A) and ك (U+0643). Quoted Arabic text is the exception.
- [PREFERRED] Verified Afghan spelling examples include امریکا، داکتر، پولیس. `[VERIFY]` project spellings for پروگرام/کورس، تلیفون/تیلیفون and similar loanword variants before treating them as settled.
- [PREFERRED] Keep English product names, URLs, email addresses, and acronyms left-to-right inside Dari sentences; check that punctuation does not jump to the wrong side in the final rendered file.

### 4.4 Punctuation and mixed-direction text

- Put the Dari sentence in RTL order; embed English names or URLs as LTR islands.
- Use Dari punctuation in Dari text: ، ؟ ؛. Do not put a space before them; put one space after where a space is needed.
- Check final rendering in Word/PDF/web, not only in raw text. Spaces and punctuation are directionally neutral and can jump to the wrong side of an English name, number, or URL.
- For phone numbers and email addresses, keep the number/address itself LTR even inside an RTL paragraph. Isolate the LTR run when punctuation or brackets sit at its edge.

### 4.5 Dari-only document layout

the maintainer project rule for Dari-only Word/PDF documents:

- Heading numbers come first from the right: number, then heading text.
- In tables, the subject/term column comes first on the right; explanation columns follow to the left.
- Verify column order at the table-structure level, not only by looking at RTL text inside cells.
- Prefer Persian/Dari numerals in headings where the document style uses them; do not let automatic numbering silently switch to Western digits.

Verification note (2026-11-28): ZWNJ, Persian ی/ک code points, and bidirectional-text handling are confirmed by Unicode/W3C-style sources. The silent-ه rule is confirmed for ordinary modern prose, with the Afghan official-orthography caveat above. Sources: Brill Arabic/Persian encoding best practices — https://connect.brill.com/display/BE/Encoding+and+keying-in+of+Arabic+and+Persian+%28Farsi%29+text%3A+best+practices?src=contextnavpagetreemode ; W3C Unicode Bidirectional Algorithm basics — https://www.w3.org/International/articles/inline-bidi-markup/uba-basics ; Dari orthography note — https://fa.wikipedia.org/wiki/%D9%81%D8%A7%D8%B1%D8%B3%DB%8C_%D8%AF%D8%B1%DB%8C

## 5. Grammar, verb structures, and natural syntax

### 5.1 Sentence architecture

- Dari canonical order is SOV, but word order is flexible for topic and emphasis. Restructure English SVO and heavy subordinate clauses into clear Dari order without forcing every sentence into a rigid SOV template.
- Break dense English noun stacks into clauses. Example: “community-based sustainable livelihood intervention framework” should become a clear Dari sentence about a framework/program that supports sustainable livelihoods at community level, not a word-for-word chain.

### 5.2 Active voice and compound verbs

- [AVOID] گزارش توسط تیم بررسی شد و مشکل حل گردید.
- [PREFERRED] تیم این گزارش را بررسی کرد و مشکل را برطرف ساخت.
- Prefer natural compound verbs and direct subjects where the actor is known.
- Passive with شدن is legitimate when the actor is unknown, unimportant, or deliberately not named: در بسته شد، میز چیده شده است. Do not ban توسط; use it only when naming the agent in a passive frame is clearer than making the agent the subject.
- A natural alternative is an unspecified third-person plural active: گزارش را بررسی کردند. Use it when Dari would say “they did it” without naming who.

### 5.3 Progressive and tense nuances

- Formal written: در حال بررسی است، جریان دارد، در دست اجرا است, depending on meaning. Simple present with a time cue can also carry progressive meaning: همین حالا کتاب می‌خوانم.
- [AVOID] Do not import the Iranian داشتن progressive as the default Afghan form: دارم کتاب می‌خوانم. Afghan Dari commonly lets می‌خوانم cover both “I read” and “I am reading,” with حالا/همین حالا when the ongoing sense must be explicit.
- Conversational Afghan ongoing/perfect-continuous patterns include past participle + روان + بودن: باران باریده روان است، درس خوانده روان است. Tag these as spoken/colloquial; do not import them into formal prose without a reason.
- [AVOID] Iranian spoken contractions in written Afghan Dari: می‌ریم، می‌خوام، بشه، داره as casual contractions.

### 5.4 Politeness and titles

- Use شما with plural verb forms for polite singular and plural address in formal and semi-formal requests: لطفاً، بفرمایید، ارسال نمایید.
- Use ایشان for a respected third person where the register requires it; use titles such as محترم، جناب، خانم، آقا where appropriate, without making the text stiff or overly ceremonial. Institutional protocol overrides generic title habits.
- Soften refusals, corrections, and requests where Afghan professional norms expect courtesy; do not copy blunt English directness word for word.

Verification note (2026-11-28): canonical SOV with flexible order, passive use when the agent is unknown/unimportant, Afghan absence of the Iranian داشتن progressive as a default, colloquial روان patterns, and شما as polite address are supported. Sources: Persian dependency parsing — https://preview.aclanthology.org/credits/W13-4912.pdf ; Afghan Persian grammar — https://persianlanguageonline.com/introduction-to-afghan-persian-part-3-grammar/ ; Dari intermediate textbook excerpt — https://anyflip.com/qket/qxof/basic/201-250 ; شما — https://en.wiktionary.org/wiki/%D8%B4%D9%85%D8%A7#Persian

## 6. Register, tone, and audience matrix

These four registers are practical bands on a continuum, not separate languages. Written Dari registers share most grammar; the differences are mainly vocabulary, sentence length, address forms, and how much spoken Kabul morphology is allowed. “Media” means a clear, factual news style; it is an editorial standard for our writing, not a claim that every outlet is neutral.

| Register | Use for | Style markers |
|---|---|---|
| Official / administrative | Government letters, NGOs, UN agencies, legal/HR policies, proposals | Polite plural, precise terms, complete sentences, restrained tone. |
| Media / journalistic | News, reports, press releases, explainers | Clear, neutral, factual; Afghan media vocabulary; minimal ornament. |
| Semi-formal / educational & business | Websites, guides, newsletters, training manuals, blogs | Clear and warm; short sentences; practical wording. |
| Conversational / social media | Captions, community posts, friendly messages | Natural Kabul conversational style: spoken endings such as کنین/بزنین/دارین, اگه, روان کردن، زنگ زدن; keep شما unless the relationship is clearly familiar; never Tehran slang. |

Same message across registers:

- English: “Please send the completed form by Thursday. If you need help, contact our office.”
- Official: لطفاً فورم تکمیل‌شده را تا روز پنجشنبه ارسال فرمایید. در صورت نیاز به کمک، با دفتر ما در تماس شوید.
- Media: از متقاضیان خواسته شده است فورم تکمیل‌شده را تا روز پنجشنبه بفرستند. معلومات بیشتر از دفتر مربوط قابل دریافت است.
- Semi-formal: لطفاً فورم تکمیل‌شده را تا پنجشنبه بفرستید. اگر کمک لازم دارید، با دفتر ما تماس بگیرید.
- Conversational Kabul: فورم تکمیل‌شده را تا پنجشنبه روان کنین؛ اگه کمک لازم دارین، به دفتر ما زنگ بزنین.

`[VERIFY]` Review conversational examples with the maintainer so they reflect his preferred Kabul spoken style without drifting into slang.

Verification note (2026-11-28): Dari style varies by formality, with written form as the basis of formal style; spoken polite second-person plural commonly uses ـین (هستین، دارین، ببخشین). Sources: Dari IPA illustration — https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E6FE187B387C9A3C2C2B79A3278BC697/S0025100315000390a.pdf/div-class-title-dari-afghan-persian-div.pdf ; Dari phrasebook — https://celcar.indiana.edu/materials/phrasebooks2/dari_phrasebook_5x7.pdf

## 7. English-to-Dari transcreation playbook

### 7.1 Rules

- Translate the speech act: request, warning, invitation, reassurance, instruction, or persuasion.
- For idioms, use this order: (1) a natural Dari idiomatic equivalent; (2) a Dari phrase with similar meaning but different imagery; (3) a plain paraphrase of the meaning; (4) preserve the English image only in literary/creative text where the image itself matters, with context if needed. Do not preserve the English image by default.
- Unpack abstract nouns. Terms such as accountability, empowerment, resilience, stakeholder, onboarding, user experience, scalability, mindset, feedback loop, and seamless need a definition, context, and example before a Dari equivalent is chosen.
- Adapt marketing hype into credible Dari. Avoid literal versions of “unlock your potential,” “game-changer,” and “don't miss out” if they sound cheesy or absurd. Transcreation may change wording and imagery; it must not invent claims, prices, deadlines, scarcity, or benefits.

### 7.2 Required example format

For every important transformation, record:

- English source
- Flawed literal/Iranian output
- Natural Afghan Dari
- Why the correction works
- Register/domain

### 7.3 Seed transformations

1. English: “Please submit your ID card and application to the municipality office by May 15.”  
   Avoid: لطفاً شناسنامه و درخواست خود را تا ۲۵ اردیبهشت به شهرداری تحویل دهید.  
   Preferred: لطفاً تذکره و درخواست خود را تا ۲۵ ثور به دفتر شاروالی تسلیم نمایید.  
   Why: Afghan administrative terms and Afghan month replace Iranian terms. For official use, verify the exact Gregorian–Solar Hijri conversion for the specific year.

2. English: “Let's touch base next week to make sure we are on the same page.”  
   Avoid: بیایید هفتهٔ آینده پایه را لمس کنیم تا مطمئن شویم در یک صفحه هستیم.  
   Preferred: بیایید هفتهٔ آینده یک بار دیگر صحبت کنیم تا مطمئن شویم که هر دو برداشت یکسان داریم و هماهنگ هستیم.  
   Why: intent is reconnecting and aligning, not touching a base or sharing a page.

3. English: “The report was reviewed by the team and the issue was resolved.”  
   Avoid: گزارش توسط تیم بررسی شد و مشکل حل گردید.  
   Preferred: تیم این گزارش را بررسی کرد و مشکل را برطرف ساخت.  
   Why: the actor is known, so active Dari is clearer than an English passive calque. Passive remains available when the actor is unknown, unimportant, or deliberately not named.

Verification note (2026-11-28): idiom strategy order and MT/LLM literal-idiom risk are supported by localization practice and Persian–English idiom research. Sources: POEditor idiom localization — https://poeditor.com/blog/translating-idioms/ ; *Large Language Models for Persian ↔ English Idiom Translation* — https://preview.aclanthology.org/master-new-author-system/2025.naacl-long.405.pdf

## 8. Cultural context, pragmatics, and sensitivity

- Variation first: Afghanistan has no single etiquette script for every setting. Norms vary by group, family, age, status, urban/rural context, and relationship. Use cultural notes as prompts to check fit, never as claims about all Afghans.
- Greetings and openings: السلام علیکم / سلام and brief health or welfare inquiries can matter in interpersonal openings. Match the channel: a community message, a formal letter, a notice, and a UI label do not need the same greeting weight.
- Requests: use courtesy framing where appropriate; directness should fit the relationship and institution. Indirectness may soften a request, but instructions, deadlines, safety information, and eligibility rules must stay clear.
- Refusals and corrections: soften without hiding the decision. State the limit clearly, then offer the next step if one exists.
- Titles and family boundaries: titles can matter more than first names for elders and superiors. Do not ask about wives or female relatives unless the relationship and context clearly make it appropriate.
- Religious/cultural expressions: expressions such as ان‌شاءالله، به امید موفقیت، با احترام، خدا حافظ may fit community or formal contexts; use them naturally and not as decoration in secular/international text where they would distract.
- Audience sensitivity: consider urban/rural readers, diaspora/inside-Afghanistan readers, literacy level, and whether a term is regionally marked.
- Neutrality: do not add political, ethnic, or institutional claims that are not in the source. Keep unconfirmed institutional details marked as unconfirmed.
- Ambiguity protocol: if an English word has multiple Dari outcomes and context does not settle it, ask the user or present the ambiguity briefly.

Verification note (2026-11-28): etiquette variation, greeting importance, title use, and indirect/respectful communication are supported, with the anti-stereotype caution above. Sources: Encyclopaedia Iranica, Etiquette in Afghanistan — https://www.iranicaonline.org/articles/etiquette-iii-etiquette-in-afghanistan/ ; Switchboard culturally aware communication — https://www.switchboardta.org/getting-to-know-afghan-newcomers-considerations-for-culturally-aware-communication/?mc_cid=4d9dd68ed8&mc_eid=0e1c01c6c9

## 9. Domain mini-glossaries to build

Build separate glossaries, with register notes, for:

1. Technology, AI, and digital products: UI labels, buttons, errors, account terms, data terms.
2. Business, management, and marketing: emails, customer support, pricing, branding, calls to action.
3. NGO, development, and public information: humanitarian, education, health, legal/civic terms.
4. Education and training: instructions, exercises, feedback, assessment language.

Each glossary row should include: concept ID, English term, part of speech or UI role, short definition, context/example sentence, preferred Afghan Dari, admitted variants, avoid/do-not-use forms, do-not-translate flag where relevant, domain/register, usage notes, source, status, and review date/owner.

Prioritize terms that are ambiguous, high-frequency, legally or medically consequential, safety-related, brand/UI-critical, or repeatedly mistranslated. Ordinary vocabulary belongs in the contrastive lexicon; domain glossaries control concepts whose wrong equivalent changes meaning or action.

First domain glossary (2026-11-28): `domain-glossary-technology-ai.csv` covers Technology, AI, and digital products with 68 rows: 13 verified, 34 verified-nuance, and 21 verify. It includes core tech terms, UI/account actions, telecom terms, AI terms, and localization terms. Afghan-attested rows rely mainly on Etisalat Dari telecom usage and the contrastive lexicon; AI/UI rows without Afghan attestation stay `verify` until the maintainer or Afghan sources confirm them.

Second domain glossary (2026-11-28): `domain-glossary-business-marketing.csv` covers Business, management, and marketing with 78 rows: 43 verified, 29 verified-nuance, and 6 verify. It includes pricing, invoices/bills/receipts, sales operations, customer support, branding, social content, and calls to action. Marketing rows carry guardrails: never invent prices, discounts, deadlines, scarcity, warranty/refund terms, or results. Afghan-attested rows rely mainly on Etisalat Dari business pages, Daftarak Afghan accounting, Broozsoft Afghan graphic/marketing pages, and Pajhwok Media Service wording.

Third domain glossary (2026-11-28): `domain-glossary-ngo-development.csv` covers NGO, development, and public information with 81 rows: 27 verified, 39 verified-nuance, and 15 verify. It includes humanitarian assistance, affected groups, program cycle terms, accountability/protection, health/WASH, education, and legal/civic terms. Guardrails: never promise aid or eligibility, protect personal data, publish names/photos only with consent, and verify dates, places, case counts, referral pathways, and legal/medical wording. Afghan-attested rows rely mainly on UNICEF Dari situation reports, UNAMA Dari human-rights/protection reports, Afghan Dari news wording for humanitarian funds, and AHF accountability guidance for concepts.

Fourth domain glossary (2026-11-28): `domain-glossary-education-training.csv` covers Education and training with 91 rows: 34 verified, 50 verified-nuance, and 7 verify. It includes school/university levels, curriculum and materials, classroom instructions, exercises, assessment/feedback, attendance/admin, degrees, and training terms. Guardrails: do not invent grades, pass thresholds, exam dates, admissions, scholarships, or certificate status; keep feedback respectful and specific. Afghan-attested rows rely mainly on Ministry of Education textbook wording, UNICEF Dari education reporting, Afghan university pages, and Afghan assessment research for concepts. With this file, all four planned domain glossaries are built.

Verification note (2026-11-28): termbase fields and humanitarian-glossary purpose are supported by terminology-management practice and CLEAR Global/TWB glossary work. Sources: Microsoft terminology guidance — https://learn.microsoft.com/it-it/globalization/localization/managing-terminology ; CLEAR Global/TWB — https://translatorswithoutborders.org/blog/how-language-service-providers-change-lives-sponsor-twb/

## 10. Common AI failure modes

Maintain 15–20 diagnostic patterns in `examples-and-failures.md`. Seed patterns:

- Iranian administrative vocabulary in Afghan text.
- Iranian calendar months and wrong date conversions.
- Literal English idioms and metaphors.
- Passive calques with توسط where the actor is known and active Dari is clearer.
- Register bleeding between Tehran slang, bureaucracy, and Afghan speech.
- Arabic ي/ك, broken ZWNJ, mixed digit sets, and PDF/OCR word reversal.
- Over-formal archaisms where plain Dari is clearer.
- Dialect confusion: Dari, Iranian Persian, Tajiki, and Pashto-influenced forms mixed without a reason.
- Cultural mistranslation: fluent wording that misses implicit social norms or agrees with a culturally wrong premise.
- False fluency: invented facts, titles, dates, citations, contacts, prices, or institutional status in confident Dari.
- Marketing hype translated literally or strengthened with invented claims.
- English noun stacks copied as Dari chains.

Verification note (2026-11-28): failure modes are supported by Persian/Dari LLM evaluation, idiom-translation research, Persian text-normalization work, and hallucination research. Sources: Inclusive NLP evaluation — https://neurips.cc/virtual/2025/loc/san-diego/133004 ; Persian factual-conceptual gap — https://arxiv.org/abs/2602.17623 ; persian-rag technical report — https://zenodo.org/records/23923535

## 11. Self-audit QA checklist

Before delivering a Dari draft or edit, check:

1. Meaning: does the Dari say what the source says, with no added facts?
2. Afghan vocabulary: any Iranian-only terms, Farhangestan coinages, or Tehran slang?
3. Calendar: Afghan Solar Hijri months only, with date conversion checked if official?
4. Orthography: ی/ک, ZWNJ, silent ه suffixes, spelling preferences, numerals consistent?
5. Syntax: natural Dari order, no English SVO copy, no dense noun stack?
6. Voice: active where natural; توسط passives justified?
7. Register: one consistent tier for the audience and purpose?
8. Politeness: شما/forms/titles fit the context?
9. Culture: greetings, softening, religious expressions, and institutional terms fit Afghanistan?
10. Rendering: RTL/LTR punctuation, URLs, emails, phone numbers, and tables display correctly?

## 12. Research methodology and source hierarchy

Priority order for verification:

1. Academy of Sciences of Afghanistan orthography/grammar conventions, Afghan Ministry of Education language standards, and linguistic scholarship on Kabul Dari.
2. Real-world Afghan standard usage: Afghan-facing media and institutions such as BBC Dari/Persian Afghanistan coverage, TOLOnews, Radio Azadi Dari, and UN/NGO Dari localization glossaries for Afghanistan.
3. Iranian Persian style guides and Farhangestan lists only for contrast: identify terms to avoid, never as the target standard.

Research rule: a term is not confirmed because one model produced it. Confirm through Afghan sources, the user's judgment, or repeated real-world Afghan usage.

## 13. Living-document protocol

- Add new research to `research-log.md` first.
- Add before/after cases to `examples-and-failures.md`.
- Add structured terms to `glossary-starter.csv`.
- Merge only confirmed rules into this guide; keep uncertain items marked `[VERIFY]`.
- Record the maintainer-specific preferences and exceptions explicitly. Example: if a project prefers دانشگاه over پوهنتون, record the scope of that exception.
- After each merge, update the version log and re-run a small test set of Dari tasks.

## 14. Open decisions

- Numeral policy by document type.
- Spelling preferences for سافت‌ویر/سافتویر، تلیفون/تیلیفون, and similar variants.
- Conversational Kabul examples: how spoken should social-media Dari be?
- Institutional exceptions: پوهنتون/دانشگاه, محصل/دانشجو, and ministry/NGO-specific terms.
- Whether to produce a Word export later; Markdown remains canonical for AI use unless the maintainer decides otherwise.

## 15. Version log

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-11-28 | Created preliminary working guide from the user's uploaded master instruction prompt; added project folder, research log, examples/failures intake, and glossary starter. |
| 0.2 | 2026-11-28 | First verification pass for Sections 1–3: confirmed core AI-bias/ZWNJ diagnosis, Kabuli standard, calendar, and seed lexicon; added nuances for سرک/خیابان، پاسپورت/گذرنامه، طرزالعمل/دستورالعمل، پوهنتون/دانشگاه، مقبول, and remaining `[VERIFY]` items. |
| 0.3 | 2026-11-28 | Verification pass for Sections 4–6: confirmed ZWNJ/ی‌ک/bidi rules with Afghan official-orthography caveat; corrected mechanical ZWNJ and Iranian داشتن progressive guidance; clarified passive use; revised register examples and marked registers as a continuum. |
| 0.4 | 2026-11-28 | Verification pass for Sections 7–10: added idiom strategy order and no-invented-claims rule; strengthened cultural guidance with variation/anti-stereotype caution; expanded glossary fields; added dialect-confusion, cultural-mistranslation, false-fluency, and PDF/OCR failure modes. |
| 0.5 | 2026-11-28 | Lexicon expansion: glossary grew from 24 to 145 rows (63 verified, 78 verified-nuance, 4 verify); نان meal sense upgraded to verified-nuance; Section 3 now summarizes the expansion batch and sources. |
| 0.6 | 2026-11-28 | Register/example pass: added register_labels, example_register, and example_sentence columns to all 145 glossary rows; examples use restrained Kabul conversational forms pending the user's depth review. |
| 0.7 | 2026-11-28 | First domain glossary: built domain-glossary-technology-ai.csv with 68 Technology/AI rows and full termbase fields; 21 rows remain verify pending Afghan attestation or the maintainer review. |
| 0.8 | 2026-11-28 | Second domain glossary: built domain-glossary-business-marketing.csv with 78 business/marketing rows; pricing, invoice, branding, support, and CTA terms include no-invented-claims guardrails. |
| 0.9 | 2026-11-28 | Third domain glossary: built domain-glossary-ngo-development.csv with 81 NGO/development/public-information rows; protection, accountability, health, and legal/civic terms include consent, privacy, and no-promised-aid guardrails. |
| 1.0 | 2026-11-28 | Fourth domain glossary: built domain-glossary-education-training.csv with 91 education/training rows; all four planned domain glossaries are now built, still preliminary pending the maintainer review of verify rows. |
| 1.1 | 2026-11-28 | Prohibited Iranian coined terms: added prohibited-iranian-terms.txt with 1,057 terms for training/QA; prefer Afghan Dari usage or established English loanwords used in Afghanistan. |
| 1.2 | 2026-11-28 | Clear-writing foundations supplement: added dari-clear-writing-foundations.md covering Dari sentence architecture, verbs, register, paragraph structure, translation workflow, and QA. |
| 1.3 | 2026-11-28 | Translation best-practices supplement: added translation-best-practices-dari.md covering translation types, brief, localization/transcreation, legal/technical safeguards, workflow, and MQM-style QA. |
| 1.4 | 2026-11-28 | Copy-ready model instructions: added gemini-dari-skill-instructions.md distilling hard rules for editing, translating, and drafting from scratch. |
