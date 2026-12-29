Last updated: 2026-12-08

# مكتبة safetext للغة APL

مكتبة safetext للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `safetext`.

## التثبيت

```
عمار مكتبة تحميل safetext
```

أو من داخل مشروعك:

```apl
استورد safetext
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `safetext`، فلازم تكون متسطبة:

```
pip install safetext
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 19، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سافيتيكست_بروفانيتي_تشيكير` | `safetext.ProfanityChecker` | دالة |
| `سافيتيكست_بروفانيتي_تشيكير_تشيك` | `safetext.ProfanityChecker.check` | دالة |
| `سافيتيكست_بروفانيتي_تشيكير_جلب_باد_كلمات` | `safetext.ProfanityChecker.get_bad_words` | دالة |
| `سافيتيكست_بروفانيتي_تشيكير_سينسور` | `safetext.ProfanityChecker.censor` | دالة |
| `سافيتيكست_ساف_نص` | `safetext.SafeText` | دالة |
| `سافيتيكست_ساف_نص_تشيك_بروفانيتي` | `safetext.SafeText.check_profanity` | دالة |
| `سافيتيكست_ساف_نص_جلب_باد_كلمات` | `safetext.SafeText.get_bad_words` | دالة |
| `سافيتيكست_ساف_نص_سينسور_بروفانيتي` | `safetext.SafeText.censor_profanity` | دالة |
| `سافيتيكست_ساف_نص_ضبط_لانجواج` | `safetext.SafeText.set_language` | دالة |
| `سافيتيكست_ساف_نص_ضبط_لانجواج_فروم_سرت` | `safetext.SafeText.set_language_from_srt` | دالة |
| `سافيتيكست_ساف_نص_ضبط_لانجواج_فروم_نص` | `safetext.SafeText.set_language_from_text` | دالة |
| `سافيتيكست_موديرات_كونتينت_API` | `safetext.ModerateContentAPI` | دالة |
| `سافيتيكست_موديرات_كونتينت_API_تشيك` | `safetext.ModerateContentAPI.check` | دالة |
| `سافيتيكست_موديرات_كونتينت_API_جلب_باد_كلمات` | `safetext.ModerateContentAPI.get_bad_words` | دالة |
| `سافيتيكست_موديرات_كونتينت_API_سينسور` | `safetext.ModerateContentAPI.censor` | دالة |
| `سافيتيكست_وتيلس_افيلابل_لانجواجيس` | `safetext.utils.available_languages` | دالة |
| `سافيتيكست_وتيلس_ديتيكت_لانجواج_فروم_سرت` | `safetext.utils.detect_language_from_srt` | دالة |
| `سافيتيكست_وتيلس_ديتيكت_لانجواج_فروم_نص` | `safetext.utils.detect_language_from_text` | دالة |
| `سافيتيكست_وتيلس_ينيتياليز_ديتيكتور` | `safetext.utils.initialize_detector` | دالة |
