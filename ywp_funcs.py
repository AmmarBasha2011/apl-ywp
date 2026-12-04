"""مكتبة YWP (Your Wanted Products) للغة APL: أسماء عربية لدوال YWP.

كود YWP الأصلي (الإصدار 15.2، MIT) منسوخ في المجلد YWP، والأسماء الإنجليزية شغالة زي ما هي.
"""

import os
import re

_HERE = os.path.dirname(os.path.abspath(__file__))

YWP_FUNCS = {
    "خادم_ywp": "YWP.Server",
    "مترجم_ywp": "YWP.Translate",
    "أنشئ_ملف_ywp": "YWP.Files.create_file",
    "افتح_ملف_ywp": "YWP.Files.open_file",
    "احذف_ملف_ywp": "YWP.Files.delete_file",
    "احذف_كل_الملفات_ywp": "YWP.Files.delete_all_files",
    "افتح_موقع_ywp": "YWP.Websites.open_website",
    "معلومات_عملة_ywp": "YWP.Crypto.token_information",
    "شغّل_صوت": "YWP.Audios.play_audio",
    "شغّل_مقطع_صوتي": "YWP.Audios.play_sound",
    "شغّل_صوت_من_رابط": "YWP.Audios.play_audio_online",
    "سجّل_صوت": "YWP.Audios.record_audio",
    "حوّل_صوت_لنص": "YWP.Audios.transcribe_audio",
    "أوقف_التسجيل": "YWP.Audios.stop_recording",
    "حوّل_نص_لصوت": "YWP.Audios.text_to_speech",
    "أنشئ_فيديو_ywp": "YWP.VideosCreator.Basic.basic_video_creator",
    "شفّر_aes_ywp": "YWP.endecrypt.aes.encrypt",
    "فك_aes_ywp": "YWP.endecrypt.aes.decrypt",
    "شفّر_بلوفيش_ywp": "YWP.endecrypt.BlowFish.encrypt",
    "فك_بلوفيش_ywp": "YWP.endecrypt.BlowFish.decrypt",
    "شفّر_base64_ywp": "YWP.endecrypt.Base64.encrypt",
    "فك_base64_ywp": "YWP.endecrypt.Base64.decrypt",
    "شفّر_hex_ywp": "YWP.endecrypt.Hex.encrypt",
    "فك_hex_ywp": "YWP.endecrypt.Hex.decrypt",
    "أنشئ_init_ywp": "YWP.Libraries.Basic.init_creator",
    "أنشئ_setup_ywp": "YWP.Libraries.Basic.basic_setup_file_creator",
    "أنشئ_ملف_رفع_ywp": "YWP.Libraries.Basic.upload_file_creator",
    "اطبع_حرف_حرف_ywp": "YWP.printstyle.print_one",
    "اطبع_نص_متدرج_ywp": "YWP.printstyle.print_all",
    "مساعدة_ywp": "YWP.help",
}

YWP_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(map(re.escape, YWP_FUNCS.keys()), key=len, reverse=True)) + r")\s*\("

YWP_METHODS = {
    "مسار_ywp": "route_flask",
    "شغّل_ywp": "run",
    "ترجم_ywp": "translate_text",
}

YWP_METHOD_PATTERN = r"\.(" + "|".join(sorted(map(re.escape, YWP_METHODS.keys()), key=len, reverse=True)) + r")\s*\("

IMPORT_CHECK = r"(?<![\w.])(?:YWP)\."
IMPORT_STATEMENT = "import sys; sys.path.insert(0, " + repr(_HERE) + "); import YWP"

YWP_HELP = [
    'اطبع_نص_متدرج_ywp("أهلا", 2) — طباعة بتأثير الكتابة',
    'شفّر_base64_ywp("ملف.txt") — تشفير ملف',
]
