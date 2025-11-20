from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import WebAppInfo, MenuButtonWebApp, WebAppData
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, aiohttp_server
from aiohttp import web
import asyncio
import os
from datetime import datetime
from database import init_db, get_user, is_premium
from ads import get_halal_ad
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://your-domain.vercel.app")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# تفعيل زر WebApp في القائمة الرئيسية
async def on_startup():
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="🎮 افتح الألعاب الحلال", web_app=WebAppInfo(url=WEBAPP_URL))
    )
    await init_db()
    print("بوت الألعاب الإسلامية شغال بفضل الله 🤲")

@dp.message(Command("start"))
async def start(message: types.Message):
    user_id = message.from_user.id
    premium = await is_premium(user_id)

    keyboard = types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(
            text="🎮 ابدأ اللعب الآن",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )],
        [types.InlineKeyboardButton(
            text="💎 اشتراك بريميوم (2$ فقط)",
            callback_data="premium"
        )],
        [types.InlineKeyboardButton(
            text="📊 المتصدرين العالميين",
            callback_data="leaderboard"
        )]
    ])

    text = f"""
السلام عليكم ورحمة الله {message.from_user.first_name} 🤲

مرحبًا في أكبر بوت ألعاب إسلامية حلال 100% في تليجرام!

🏃‍♂️ جري على الصراط المستقيم (مثل Subway Surfers)
⚔️ معركة الإيمان (مثل PUBG حلال)
🔍 بين المؤمنين (مثل Among Us حلال)
🏰 صلاح الدين الايوبي
👑 محاكي الخليفة العادل

{'✅ أنت مشترك بريميوم' if premium else '⏳ لديك 15 يوم مجانًا كاملة!'}
    """.strip()

    await message.answer(text, reply_markup=keyboard)

@dp.callback_query(F.data == "premium")
async def premium_callback(query: types.CallbackQuery):
    await query.message.edit_text("""
💎 الاشتراك البريميوم (2 دولار شهريًا فقط)

المزايا:
✅ بدون أي إعلانات
✅ كل الألعاب مفتوحة
✅ ضعف النقاط والمكافآت
✅ أولوية في التحديثات

للاشتراك تواصل مع الإدارة:
@IslamicGamesPay

الدفع حلال 100% (USDT - TRC20)
    """, reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="💳 اشترك الآن", url="https://t.me/IslamicGamesPay")]
    ]))

# عرض إعلان حلال كل 5 دقائق للمجانيين
@dp.message()
async def show_ad_periodically(message: types.Message):
    if await is_premium(message.from_user.id):
        return
    # هنا ممكن نضيف نظام timer لكل يوزر (للبساطة نعرض إعلان عشوائي أحيانًا)
    if hash(str(message.from_user.id) + str(datetime.now().minute)) % 10 == 0:
        await message.answer(get_halal_ad())

async def main():
    # للتشغيل المحلي
    await on_startup()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())