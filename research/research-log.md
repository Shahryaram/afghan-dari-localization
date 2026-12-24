# Research Log

Use this file for dated intake before rules are merged into `afghan-dari-writing-guide.md`.

## Entry template

### YYYY-MM-DD — Short title

- Source or input:
- What it claims or shows:
- Example(s):
- Affected guide section:
- Status: [VERIFY] / confirmed / rejected / needs maintainer decision
- Merge note:

## Open research queue

- Verify orthography rules against Academy of Sciences of Afghanistan and Afghan Ministry of Education standards.
- Build a 150–250 term contrastive lexicon across daily life, government, education, health, media, technology, and business.
- Collect real AI failure examples from Dari drafts and classify them by cause: Iranian bias, literal translation, register mixing, orthography, cultural/contextual miss, or fact invention.
- Test the guide with short model tasks: translation, editing, formal letter drafting, social caption, and NGO/public-information text.
- Decide numeral policy by document type: Dari digits, Western digits, or mixed technical style.
- Decide project-specific exceptions, such as when a client or institution prefers دانشگاه over پوهنتون.

## Entries

### 2026-11-28 — Project seed created

- Source or input: the maintainer supplied `Master Instruction Prompt: Afghan Dari Localization & Writing Reference Guide` and asked for a project folder for a living Dari guideline.
- What it claims or shows: AI Dari output often fails through Iranian Farsi bias, literal translation, register bleeding, orthographic inconsistency, and cultural blind spots.
- Example(s): شفاخانه vs بیمارستان; شاروالی vs شهرداری; تذکره vs شناسنامه; Afghan Solar Hijri month names.
- Affected guide section: whole guide.
- Status: preliminary seed; detailed claims remain `[VERIFY]` until source-checked.
- Merge note: created v0.1 working guide, glossary starter, and failure-example intake.

### 2026-11-28 — Sections 1–3 verification pass

- Source or input: ACL SilkRoadNLP paper on Persian/Dari/Tajiki LLM evaluation; PerSpaCor ZWNJ paper; Afghanistan 2004 constitution Article 16; Dari–Iranian terminology lists; Afghan institutional pages/documents; Dari Practical Dictionary; Afghan German Online technical-term note.
- What it claims or shows: multilingual models often treat Persian as a monolith and are predominantly trained on Iranian webspace; Persian NLP resources are skewed to the Iranian standard; ZWNJ/space and Arabic/Persian character variants affect correctness and processing; Dari was named official in the 2004 constitution and Kabuli Dari is the standard model in administration/media; Afghan Solar Hijri month names are zodiac names and differ from Iranian month names.
- Example(s): شفاخانه، شاروالی، تذکره الکترونیکی، ولایت، ولسوالی، میدان هوایی، مکتب، کتابچه، کمپیوتر، موتر، پولیس، پوهنتون، محصل، کاکا، سودا، تیار.
- Affected guide section: Sections 1–3; glossary starter.
- Status: core confirmed; several items confirmed with nuance; نان as “meal,” exact سافت‌ـویر spelling, numeral policy, and conversational-register labels remain `[VERIFY]` / maintainer decision.
- Merge note: updated guide to v0.2. Corrections made: سرک/خیابان is debated and should not be explained as simply Iranian; پاسپورت is preferred but گذرنامه is formal and not an automatic error; طرزالعمل is Afghan official while دستورالعمل also appears in Afghan instruction/procurement documents; پوهنتون is official/common while دانشگاه appears in some Afghan institutions; مقبول is everyday “pretty/beautiful” but formal/prescriptive “accepted,” so avoid ambiguity.

### 2026-11-28 — Sections 4–6 verification pass

- Source or input: Persian orthography notes on های بیان حرکت; ZWNJ references; Brill Arabic/Persian encoding best practices; W3C bidi guidance; Afghan Dari orthography note; Persian word-order/passive grammar sources; Afghan Persian grammar and Dari textbook excerpts; Dari IPA illustration; Dari phrasebook; project RTL layout rule.
- What it claims or shows: non-pronounced final ه drops before ی/ان in ordinary modern prose (زندگی، تشنگی، ستارگان), while pronounced ه is an exception; Afghan official orthography reportedly writes زنده گی but is little used in publications. ZWNJ is required for می/نمی and ها-type suffixes, but not every compound takes ZWNJ. Persian ی/ک are U+06CC/U+06A9. Bidi neutral punctuation can misplace around LTR runs. Persian canonical order is SOV with flexible order. Passive is legitimate when the agent is unknown/unimportant. Afghan Dari does not use Iranian داشتن progressive as the default; colloquial روان patterns exist. شما is polite address; spoken polite plural commonly ends in ـین.
- Example(s): زندگی، ستارگان، خانه‌ها، آشپزخانه، می‌خوانم، باران باریده روان است، هستین، دارین، ببخشین.
- Affected guide section: Sections 4–6.
- Status: core confirmed with corrections. Remaining `[VERIFY]`: Afghan official-orthography variant policy, loanword spellings such as پروگرام/کورس and تلیفون/تیلیفون, numeral policy, and the user's preferred depth for conversational Kabul examples.
- Merge note: updated guide to v0.3. Corrections made: removed آشپزخانه as a ZWNJ example; added Dari punctuation and bidi-isolation guidance; labelled Dari-only layout as the user's project rule; replaced کار کرده روان است with clearer روان examples; revised media/semi-formal/conversational sample sentences.

### 2026-11-28 — Sections 7–10 verification pass

- Source or input: idiom-localization practice; Persian–English idiom translation research; Encyclopaedia Iranica on etiquette in Afghanistan; Switchboard culturally aware communication; Microsoft terminology guidance; CLEAR Global/TWB glossary work; Inclusive NLP evaluation; Persian factual-conceptual gap study; persian-rag technical report; LLM hallucination research.
- What it claims or shows: idioms need equivalent, similar-meaning, paraphrase, neutral, or context-preserved strategies rather than literal transfer; MT/LLMs still struggle with idioms. Afghan etiquette varies by group/family/setting, while greetings, titles, respect, and indirectness can matter. Termbases need definitions, context, preferred/forbidden terms, status, and provenance. Persian/Dari LLM failure modes include cultural mistranslation, hallucinations, dialect confusion, factual-conceptual gaps, ZWNJ/character variants, mixed digits, and PDF reversal.
- Example(s): touch base/on the same page; آشپزخانه; همین حالا کتاب می‌خوانم; السلام علیکم; concept-ID glossary rows.
- Affected guide section: Sections 7–10; examples-and-failures.md.
- Status: core confirmed with corrections. Remaining `[VERIFY]`: the user's preferred conversational depth, domain-glossary build order, and any project-specific cultural examples he wants added or removed.
- Merge note: updated guide to v0.4. Corrections made: passive example now states the actor-known condition; cultural section now starts with variation/anti-stereotype caution; glossary fields expanded; failure modes expanded; three dated cases added to examples-and-failures.md.

### 2026-11-28 — Lexicon expansion batch

- Source or input: Wiktionary Dari/Iranian terminology appendix; Learn Persian Online Dari vs Farsi comparison; Persian Language Online Afghan vocabulary; Etisalat Afghanistan Dari telecom pages; Afghan government-term glossaries.
- What it claims or shows: formal Dari/Iranian contrasts include everyday objects, food, numbers, Gregorian months, country spellings, professions, and facilities; Afghan everyday vocabulary also differs in verbs/adjectives and politeness formulas; Afghan telecom usage supports انترنت، موبایل، ایمیل، اپلیکیشن، دانلود، سیم کارت; government glossaries support والی، ولسوال، تشکیل، تخصیص، شورا-type administrative vocabulary.
- Example(s): کیله، کمپل، زردک، چوکی، الماری، داکتر، تشناب، بایسکل، طیاره، کلکین، لیفت، پیسه، تیل، بادنجان رومی، بادرنگ، ناک، صباح، کلان، خرد، چتل، مانده، گپ زدن، سیل کردن، یاد داشتن، خلاص کردن، تشکر، ماما، لالا، فامیل، جناب، قابلش نیست، افغان vs افغانی.
- Affected guide section: Section 3 and glossary-starter.csv.
- Status: glossary expanded from 24 to 145 rows: 63 verified, 78 verified-nuance, 4 verify. Remaining verify rows: تکت، جاکت، نکتای، بریک spelling/register. نان meal sense upgraded from verify to verified-nuance.
- Merge note: updated guide to v0.5. Next lexicon work should add register labels and example sentences to high-frequency rows before treating the CSV as a polished table.

### 2026-11-28 — Register labels and examples pass

- Source or input: guide Section 6 register matrix; glossary domain/status fields; the user's open conversational-depth decision.
- What it claims or shows: register labels should distinguish official, media, semi-formal, conversational, formal-written, everyday, and spelling uses; examples should match the labelled register and stay generic enough not to invent institutional facts.
- Example(s): فورم را به دفتر شاروالی تسلیم نمایید؛ معلومات بیشتر از دفتر قابل دریافت است؛ فورم را تا پنجشنبه بفرستید؛ نان خوردی؟؛ جان تان جور است؟؛ او افغان است؛ افغانی نام پول افغانستان است.
- Affected guide section: Section 3 and glossary-starter.csv.
- Status: all 145 rows now have register_labels, example_register, and example_sentence. Example-register counts: semi-formal 44, conversational 42, media 22, everyday 15, official 13, formal-written 9. Remaining `[VERIFY]`: the user's preferred conversational depth and regional/diaspora fit; four loanword rows keep `[VERIFY]` in examples.
- Merge note: updated guide to v0.6.

### 2026-11-28 — First domain glossary: Technology, AI, digital products

- Source or input: guide Section 9 build order; glossary-starter technology rows; Etisalat Afghanistan Dari telecom pages; Ariana Nexus Pashto/Dari localization and training-data pages; Kabul University chatbot article; Persian Localization Lab glossary as Tier 3 contrast only.
- What it claims or shows: Afghan telecom usage supports انترنت، کمپیوتر، ایمیل، اپلیکیشن، دانلود، جستجو، پیام، سیم کارت، بسته، فعال سازی، غیرفعال سازی، امنیت حساب ایمیل. Localization work supports treating strings, locale data, digits, RTL layout, input/search, and accessibility as separate glossary concerns. Afghan AI writing supports هوش مصنوعی and چت‌بات/چتبات, while many AI terms still need Afghan attestation.
- Example(s): اپلیکیشن اتصالات را دانلود کنید؛ در انترنت جستجو کنید؛ بستهٔ انترنت را انتخاب کنید؛ هوش مصنوعی می‌تواند به نوشتن کمک کند؛ چت‌بات به پرسش‌های مشتریان پاسخ می‌دهد.
- Affected guide section: Section 9 and new file domain-glossary-technology-ai.csv.
- Status: 68 rows built: 13 verified, 34 verified-nuance, 21 verify. Verify rows concentrate in AI terms, privacy wording, upload/share/menu/keyboard, locale/accessibility/screen-reader/OCR wording.
- Merge note: updated guide to v0.7. Next domain glossary in the plan is Business, management, and marketing.

### 2026-11-28 — Second domain glossary: Business, management, marketing

- Source or input: guide Section 9 build order; glossary-starter business rows; Etisalat Afghanistan Dari business/CEO/wholesale pages; Daftarak Afghan accounting; Broozsoft Afghan graphic/marketing pages; Pajhwok Media Service Dari marketing post.
- What it claims or shows: Afghan business Dari supports کاروبار، مشتری، خدمات، محصولات، پیشکش، قیمت، نرخ، فاکتور، بل، رسید، پرداخت، فروش، نفع و ضرر، مصارف، پیشنهاد قیمت، ثبت‌نام رایگان، برند، لوگو، هویت بصری، بازاریابی آنلاین، شبکه‌های اجتماعی، پست و بنر، تماس بگیرید، همین امروز شروع کنید. Marketing copy must not invent prices, discounts, deadlines, scarcity, warranty/refund terms, or results.
- Example(s): قیمت هر کار پیش از شروع اعلام می‌شود؛ فاکتور را از طریق ایمیل ارسال کنید؛ رسید پرداخت را نگه دارید؛ لوگو چهرهٔ اول برند است؛ برای معلومات بیشتر با ما تماس بگیرید؛ همین امروز شروع کنید.
- Affected guide section: Section 9 and new file domain-glossary-business-marketing.csv.
- Status: 78 rows built: 43 verified, 29 verified-nuance, 6 verify. Verify rows: Contract, Working hours, Refund, Warranty, Free sample/preview, Terms.
- Merge note: updated guide to v0.8. Next domain glossary in the plan is NGO, development, and public information.

### 2026-11-28 — Third domain glossary: NGO, development, public information

- Source or input: guide Section 9 build order; UNICEF Afghanistan Dari humanitarian situation reports; UNAMA Dari human-rights and protection reports; Afghan Dari news wording on humanitarian funds; AHF Accountability to Affected People guidance.
- What it claims or shows: Afghan NGO Dari supports کمک‌های بشردوستانه، نیازمندان، افراد آسیب‌پذیر، نیازسنجی بشردوستانه، خدمات صحی و تغذیوی، کمک‌های نقدی چندمنظوره، حفاظت اطفال، آب فاضلاب و حفظ الصحه، تمویل‌کنندگان، سازمان‌های همکار، گزارش وضعیت بشری، حقوق بشر، محافظت افراد ملکی، نظارت، گزارش‌دهی، دادخواهی. Accountability concepts require transparency, feedback/complaints, participation, and monitoring/evaluation.
- Example(s): کمک‌های بشردوستانه به نیازمندان رسید؛ نیازسنجی بشردوستانه انجام شد؛ خدمات صحی در مرکز ثابت ارائه می‌شود؛ حقوق بشر باید محافظت شود؛ شکایت از طریق میکانیزم بازخورد ثبت شد.
- Affected guide section: Section 9 and new file domain-glossary-ngo-development.csv.
- Status: 81 rows built: 27 verified, 39 verified-nuance, 15 verify. Verify rows concentrate in safeguarding/PSEA/GBV, accountability wording, eligibility, legal aid/documentation, hotline, safe water, disability wording, host community, and referral pathways.
- Merge note: updated guide to v0.9. Next domain glossary in the plan is Education and training.

### 2026-11-28 — Fourth domain glossary: Education and training

- Source or input: guide Section 9 build order; Ministry of Education Dari textbook; UNICEF Afghanistan Dari education reporting; Afghan university Dari pages; Afghan EFL assessment research for assessment concepts.
- What it claims or shows: Afghan education Dari supports تعلیم و تربیه، وزارت معارف، مکتب، متعلم، صنف، مضمون، نصاب تعلیمی، کتاب‌های درسی، درس، معلم، تعلیمات محلی، تربیهٔ معلم، مواد درسی، پوهنتون، پوهنځی، محصل، لیسانس، ماستری، دوکتورا، امتحان، نمره، کامیاب، ناکام، مشروط. Assessment wording should distinguish امتحان، ارزیابی، بازخورد، تصحیح, and formative/summative terms need education review.
- Example(s): کتاب درسی را باز کنید؛ جواب را در کتابچه بنویسید؛ تمرین را انجام دهید؛ امتحان سالانه نزدیک است؛ بازخورد معلم را بخوانید؛ محصلین در پوهنتون درس می‌خوانند.
- Affected guide section: Section 9 and new file domain-glossary-education-training.csv.
- Status: 91 rows built: 34 verified, 50 verified-nuance, 7 verify. Verify rows: Principal/head teacher, Lesson plan, Match, Homework, Formative assessment, Summative assessment, Diploma. All four planned domain glossaries are now built.
- Merge note: updated guide to v1.0 preliminary working draft. Remaining work is the maintainer review of verify rows and future example/failure intake.

### 2026-11-28 — Prohibited Iranian coined terms list

- Source or input: the maintainer requested a deep-research list of at least 500 Iranian coined terms that should not be used in Afghan Dari, as one long list for training/QA. Sources used: Farhangestan approved computer/IT terms republished by the Informatic Society of Iran; Farhangestan first general approved terms list; بگوئیم-نگوئیم examples for well-known replacements such as رایانه and یارانه.
- What it claims or shows: Iran's Farhangestan coined Persian replacements for foreign and technical terms, including 716 computer/IT equivalents by 2007 in the cited list and a first general list of 222 public terms. Examples include رایانه، نرم‌افزار، یارانه، پیامک، پیام‌رسان، وبگاه، دادگان، سامانه، گزینگان، موشی، پرسمان، وب‌نوشت، رایا سپهر، دورنگار، پیام نگار، فن آوری.
- Example(s): رایانه، نرم‌افزار، یارانه، پیامک، وبگاه، دادگان، گزینگان، موشی، پرسمان، وب‌نوشت، دورنگار، پیام نگار.
- Affected guide section: Section 3.5 and new file prohibited-iranian-terms.txt.
- Status: 1,057 terms compiled after removing clearly shared ordinary terms. Sensitive shared/institutional terms such as دانشگاه are not treated as automatic errors.
- Merge note: updated guide to v1.1. Use the list as a blocklist for training and QA, not as a claim that every term is unintelligible to every Afghan reader.

### 2026-11-28 — Clear-writing foundations supplement

- Source or input: the maintainer requested deep research into open sources on Dari grammar, writing style, formal/informal structure, and clear-writing foundations as an AI-training supplement. Sources used: Persian Language Online Afghan grammar; Learn Persian Online Dari/Farsi differences; Cambridge Journal of the IPA Dari illustration; IAM Dari grammar/reading/writing resources; Persian grammar summaries; Unicode CLDR Persian style notes; plain-language/global-writing guidance.
- What it claims or shows: Formal written Dari shares much Persian grammar with Iranian Persian, while Afghan differences concentrate in vocabulary, pronunciation-linked forms, informal grammar, calendar names, progressive aspect, توانستن patterns, را remnants, prepositions, and register. Clear writing requires verb-final restructuring from English, careful را/ezafe use, actor clarity, short sentences, headings/lists, consistent terminology, and rendered RTL checks.
- Example(s): مریم کتاب می‌خواند؛ کتاب را خواندم؛ گزارشِ سالانه را فرستادیم؛ همین حالا کتاب می‌خوانم؛ تیم گزارش را بررسی کرد؛ اگر فورم تکمیل است، آن را بفرستید.
- Affected guide section: Section 1.5 and new file dari-clear-writing-foundations.md.
- Status: supplement v1.0 built with 14 sections. Guide updated to v1.2.
- Merge note: next useful collections are authentic Afghan example corpora by register/domain, the maintainer-approved before/after correction pairs, and a test set for model evaluation.

### 2026-11-28 — Translation best-practices supplement

- Source or input: the maintainer requested a detailed guide to translation best practices into Farsi/Dari, with translation treated as an art and standards-based practice. His default: not word-by-word; intention should be conveyed and localized, with close control reserved for contracts and similar high-stakes texts. Sources used: dynamic equivalence/skopos summaries; CIOL translation/localisation/transcreation distinction; ISO 17100 process summaries; legal contract translation guidance; translation brief practice; English-Persian cultural translation research; idiom-strategy research; MQM-style quality categories.
- What it claims or shows: Translation quality depends on purpose, audience, text type, risk, terminology, revision, and locale conventions. Literal translation often fails for idioms, humor, religious references, and sociocultural norms. Legal translation must preserve legal effect, defined terms, modality, numbering, and cross-references rather than surface word order.
- Example(s): ما قرارداد را دیروز دریافت کردیم؛ تیم گزارش را بررسی کرد؛ چارچوبی که از معیشت پایدار در سطح جامعه حمایت می‌کند؛ اگر فورم تکمیل است، آن را بفرستید.
- Affected guide section: Section 1.6 and new file translation-best-practices-dari.md.
- Status: supplement v1.0 built with 14 sections. Guide updated to v1.3.
- Merge note: use the supplement to classify each translation job before drafting; high-risk legal/medical/safety/financial translations remain drafts until the maintainer approves the exact final text.

### 2026-11-28 — Copy-ready Gemini Dari skill instructions

- Source or input: the maintainer requested the core findings distilled into copy-ready instructions for updating a Gemini skill: context, hard rules, and separate instructions for editing, translating, and drafting from scratch. Word lists were not to be embedded because he can attach them separately; examples were to be minimal.
- What it claims or shows: The prompt distills the guide, clear-writing supplement, translation supplement, glossaries, and prohibited-terms list into one instruction block for another AI model.
- Example(s): تیم گزارش را بررسی کرد as the single standard example for active Dari when the actor is known.
- Affected guide section: Section 1.7 and new file gemini-dari-skill-instructions.md.
- Status: prompt file built. Guide updated to v1.4.
- Merge note: attach glossaries and prohibited-terms list separately in Gemini; the prompt tells the model to treat attachments as controlling references.
