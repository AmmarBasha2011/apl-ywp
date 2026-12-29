Last updated: 2026-12-04

# مكتبة YWP للغة APL

نسخة معرّبة من [YWP (Your Wanted Products)](https://pypi.org/project/YWP/) على PyPI (الإصدار 15.2، رخصة MIT، عمار الخطيب). كل الأسماء الإنجليزية الأصلية شغالة زي ما هي، والعربي إضافة جنبها.

## التثبيت

```
عمار مكتبة تحميل ywp
```

كود YWP الأصلي جوّه المجلد `YWP`، فمش محتاج `pip install YWP`. تعديل واحد عليه: استيراد flask وnumpy وgoogletrans بقى اختياري، فالمكتبة بتفتح من غيرهم، والجزء اللي بيحتاج حزمة منهم بس هو اللي بيطلبها (`pip install flask` مثلًا للخادم). الدوال اللي بتسأل المستخدم بـ input (`*_inuser`) ودوال النظام (إسبات، إعادة تشغيل، إيقاف) ماتعرّبتش عمدًا.

## الاستخدام

```apl
اطبع_نص_متدرج_ywp("أهلا من APL", 2)
```

## الكلمات اللي بتضيفها

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `خادم_ywp` | `Server` | دالة/صنف |
| `مترجم_ywp` | `Translate` | دالة/صنف |
| `أنشئ_ملف_ywp` | `Files.create_file` | دالة/صنف |
| `افتح_ملف_ywp` | `Files.open_file` | دالة/صنف |
| `احذف_ملف_ywp` | `Files.delete_file` | دالة/صنف |
| `احذف_كل_الملفات_ywp` | `Files.delete_all_files` | دالة/صنف |
| `افتح_موقع_ywp` | `Websites.open_website` | دالة/صنف |
| `معلومات_عملة_ywp` | `Crypto.token_information` | دالة/صنف |
| `شغّل_صوت` | `Audios.play_audio` | دالة/صنف |
| `شغّل_مقطع_صوتي` | `Audios.play_sound` | دالة/صنف |
| `شغّل_صوت_من_رابط` | `Audios.play_audio_online` | دالة/صنف |
| `سجّل_صوت` | `Audios.record_audio` | دالة/صنف |
| `حوّل_صوت_لنص` | `Audios.transcribe_audio` | دالة/صنف |
| `أوقف_التسجيل` | `Audios.stop_recording` | دالة/صنف |
| `حوّل_نص_لصوت` | `Audios.text_to_speech` | دالة/صنف |
| `أنشئ_فيديو_ywp` | `VideosCreator.Basic.basic_video_creator` | دالة/صنف |
| `شفّر_aes_ywp` | `endecrypt.aes.encrypt` | دالة/صنف |
| `فك_aes_ywp` | `endecrypt.aes.decrypt` | دالة/صنف |
| `شفّر_بلوفيش_ywp` | `endecrypt.BlowFish.encrypt` | دالة/صنف |
| `فك_بلوفيش_ywp` | `endecrypt.BlowFish.decrypt` | دالة/صنف |
| `شفّر_base64_ywp` | `endecrypt.Base64.encrypt` | دالة/صنف |
| `فك_base64_ywp` | `endecrypt.Base64.decrypt` | دالة/صنف |
| `شفّر_hex_ywp` | `endecrypt.Hex.encrypt` | دالة/صنف |
| `فك_hex_ywp` | `endecrypt.Hex.decrypt` | دالة/صنف |
| `أنشئ_init_ywp` | `Libraries.Basic.init_creator` | دالة/صنف |
| `أنشئ_setup_ywp` | `Libraries.Basic.basic_setup_file_creator` | دالة/صنف |
| `أنشئ_ملف_رفع_ywp` | `Libraries.Basic.upload_file_creator` | دالة/صنف |
| `اطبع_حرف_حرف_ywp` | `printstyle.print_one` | دالة/صنف |
| `اطبع_نص_متدرج_ywp` | `printstyle.print_all` | دالة/صنف |
| `مساعدة_ywp` | `help` | دالة/صنف |
| `.مسار_ywp()` | `.route_flask()` | دالة على الكائن |
| `.شغّل_ywp()` | `.run()` | دالة على الكائن |
| `.ترجم_ywp()` | `.translate_text()` | دالة على الكائن |

## الرخصة

MIT. حقوق الكود الأصلي: Ammar Elkhateeb (2024). انظر `LICENSE`.
