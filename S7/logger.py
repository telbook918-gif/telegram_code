# ایمپورت logging: برای لاگ‌گیری رویدادها (INFO سطح: جزئیات متوسط).
import logging
# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# logging.basicConfig: تنظیم پایه لاگ (سطح INFO، فرمت با زمان/سطح/پیام، handlers: فایل 'bot.log' با UTF-8 + کنسول).
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler('bot.log', encoding='utf-8'), logging.StreamHandler()]
)
# logging.getLogger: logger برای ماژول فعلی (__name__: نام فایل).
logger = logging.getLogger(__name__)

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("simple_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("start"): فقط /start.
@app.on_message(filters.command("start"))
async def start_handler(client, message):
    # logger.info: لاگ info با فرمت (from_user.id: آیدی فرستنده، chat.id: آیدی چت).
    logger.info(f"دستور /start از کاربر {message.from_user.id} در چت {message.chat.id}")
    try:
        # message.reply: پاسخ رو به چت ارسال می‌کنه.
        await message.reply("سلام! به بات ساده خوش اومدی. 😊")
        logger.info("پاسخ /start ارسال شد.")
    except Exception as e:  # Exception: هندل کلی خطاها.
        logger.error(f"خطا در پاسخ /start: {e}")  # logger.error: لاگ خطا.

# if __name__ == "__main__": فقط اگر مستقیم اجرا بشه، run کنه (برای import ایمن).
if __name__ == "__main__":
    logger.info("شروع بات ساده")
    app.run()  # ربات رو استارت می‌زنه (polling).
    logger.info("توقف بات")