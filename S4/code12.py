# ایمپورت logging: برای لاگ‌گیری رویدادها (INFO سطح: فقط info و بالاتر).
import logging
# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# logging.basicConfig: تنظیم پایه لاگ (سطح INFO: جزئیات متوسط، خروجی به کنسول).
logging.basicConfig(level=logging.INFO)
# logging.getLogger: logger برای ماژول فعلی (__name__: نام فایل/ماژول).
logger = logging.getLogger(__name__)

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.text: هر پیام متنی.
@app.on_message(filters.text)
async def log_message(client, message):
    # logger.info: لاگ info با فرمت (first_name: نام فرستنده، text: محتوای پیام).
    logger.info(f"پیام از {message.from_user.first_name}: {message.text}")
    await message.reply("پیامت ثبت شد!")  # reply: پاسخ به چت.

app.run()  # ربات رو استارت می‌زنه (polling).