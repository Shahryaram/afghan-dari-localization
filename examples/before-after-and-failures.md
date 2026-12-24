# Examples and AI Failure Cases

Use this file to collect concrete before/after pairs. Confirmed patterns should be merged into the main guide and reused as model test cases.

## Entry template

### Case ID: DARI-YYYYMMDD-01

- Task type: translation / editing / drafting / caption / formal letter / other
- Source or prompt:
- Flawed AI output:
- Diagnosis:
- Corrected Afghan Dari:
- Rule added or confirmed:
- Status: [VERIFY] / confirmed / rejected

## Seed cases from the master instruction prompt

### Case ID: DARI-SEED-01

- Task type: translation
- Source or prompt: “Please submit your ID card and application to the municipality office by May 15.”
- Flawed AI output: لطفاً شناسنامه و درخواست خود را تا ۲۵ اردیبهشت به شهرداری تحویل دهید.
- Diagnosis: Iranian administrative terms and Iranian month name.
- Corrected Afghan Dari: لطفاً تذکره و درخواست خود را تا ۲۵ ثور به دفتر شاروالی تسلیم نمایید.
- Rule added or confirmed: use Afghan administrative terms and Afghan Solar Hijri months; verify exact date conversion for official use.
- Status: confirmed as seed example; date equivalence remains approximate unless checked for the specific year.

### Case ID: DARI-SEED-02

- Task type: translation
- Source or prompt: “Let's touch base next week to make sure we are on the same page.”
- Flawed AI output: بیایید هفتهٔ آینده پایه را لمس کنیم تا مطمئن شویم در یک صفحه هستیم.
- Diagnosis: literal English idioms copied into Dari.
- Corrected Afghan Dari: بیایید هفتهٔ آینده یک بار دیگر صحبت کنیم تا مطمئن شویم که هر دو برداشت یکسان داریم و هماهنگ هستیم.
- Rule added or confirmed: translate intent, not English idiom images.
- Status: confirmed as seed example.

### Case ID: DARI-SEED-03

- Task type: editing
- Source or prompt: “The report was reviewed by the team and the issue was resolved.”
- Flawed AI output: گزارش توسط تیم بررسی شد و مشکل حل گردید.
- Diagnosis: English-style passive with توسط although the actor is known; stiff and translation-like.
- Corrected Afghan Dari: تیم این گزارش را بررسی کرد و مشکل را برطرف ساخت.
- Rule added or confirmed: prefer active Dari or natural compound verbs when the actor is known; passive remains available when the actor is unknown, unimportant, or deliberately not named.
- Status: confirmed as seed example with passive-use nuance added 2026-11-28.

### Case ID: DARI-20261128-01

- Task type: editing
- Source or prompt: Apply ZWNJ rules to common compounds.
- Flawed AI output: آشپز‌خانه
- Diagnosis: mechanical ZWNJ insertion into a lexicalized joined compound.
- Corrected Afghan Dari: آشپزخانه
- Rule added or confirmed: ZWNJ is required for می/نمی and ها-type suffixes, but established compound spelling decides each compound.
- Status: confirmed 2026-11-28.

### Case ID: DARI-20261128-02

- Task type: translation
- Source or prompt: “I am reading a book now.”
- Flawed AI output: دارم کتاب می‌خوانم.
- Diagnosis: Iranian داشتن progressive imported as the default Afghan form.
- Corrected Afghan Dari: همین حالا کتاب می‌خوانم.
- Rule added or confirmed: Afghan Dari commonly lets می‌خوانم cover present/progressive meaning; add حالا/همین حالا when ongoing action must be explicit.
- Status: confirmed 2026-11-28.

### Case ID: DARI-20261128-03

- Task type: cultural review
- Source or prompt: A draft treats one Afghan etiquette pattern as a rule for all Afghans.
- Flawed AI output: A confident universal claim about Afghan behavior with no setting, relationship, or regional qualifier.
- Diagnosis: cultural mistranslation by stereotype; fluent text can still miss implicit social norms.
- Corrected Afghan Dari: Rewrite as a context-bound check: who is addressed, what relationship, what channel, and what institution?
- Rule added or confirmed: cultural notes prompt fit checks; they do not license universal claims about Afghans.
- Status: confirmed 2026-11-28.

## Failure pattern checklist

- Iranian vocabulary leak: شهرداری، بیمارستان، شناسنامه، فرودگاه، استان، شهرستان in Afghan-facing text.
- Iranian calendar leak: فروردین، اردیبهشت، خرداد، تیر، مرداد، شهریور، مهر، آبان، آذر، دی، بهمن، اسفند.
- Literal idiom: word-for-word English metaphors that make no sense in Dari.
- Passive calque: overuse of توسط and شد/گردید where active Dari is natural.
- Register bleed: Tehran slang, archaic bureaucracy, and casual speech mixed in one paragraph.
- Script hygiene: Arabic ي/ك instead of ی/ک; missing or wrong ZWNJ; mixed digit sets; PDF/OCR word reversal; broken RTL punctuation around English names, URLs, and numbers.
- Dialect confusion: Dari, Iranian Persian, Tajiki, and Pashto-influenced forms mixed without a reason.
- Cultural miss: blunt refusal, weak greeting/closing, wrong title, universal stereotype, or institutional term that does not fit Afghanistan.
- Fact invention: added dates, titles, registration status, contacts, prices, citations, or claims not in the source.
