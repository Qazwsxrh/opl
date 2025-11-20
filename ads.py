import random

HALAL_ADS = [
    "📖 حمل تطبيق المصحف الكامل بدون إنترنت: t.me/QuranOffline",
    "🕌 ساهم في بناء بئر ماء في أفريقيا: t.me/WaterForAfrica",
    "🎓 دورة مجانية في تجويد القرآن: t.me/TajweedFree",
    "👨‍👩‍👧‍👦 تطبيق تربية الأولاد على السنة: t.me/IslamicKidsPro",
    "🤲 تطبيق أذكار الصباح والمساء بصوت مشايخ: t.me/AzkarApp"
]

def get_halal_ad():
    return "💎 إعلان حلال:\n\n" + random.choice(HALAL_ADS) + "\n\nجزاكم الله خيرًا 🤲"