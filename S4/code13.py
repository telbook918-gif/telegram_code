# ایمپورت logging: برای لاگ‌گیری. pyrogram: Client برای self-bot، filters برای فیلترها.
import logging
from pyrogram import Client, filters

# logging.basicConfig: تنظیم لاگ (INFO: جزئیات متوسط). getLogger: logger ماژول فعلی.
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("my_self_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890")

# @app.on_message: هندلر. filters.text & filters.private: متن در DMها.
@app.on_message(filters.text & filters.private)
async def debug_forward(client, message):
    try:
        # message.forward("me"): پیام رو به Saved Messages ("me") فوروارد می‌کنه.
        await message.forward("me")
        # logger.info: لاگ موفقیت (id فرستنده).
        logger.info(f"پیام از {message.from_user.id} فوروارد شد")
    except Exception as e:  # Exception: هندل کلی خطاها.
        # logger.error: لاگ خطا.
        logger.error(f"خطا تو فوروارد: {str(e)}")
        await message.reply("یه مشکل پیش اومد! دوباره امتحان کن.")  # reply: اطلاع خطا به کاربر.

app.run()  # self-bot رو استارت می‌زنه (polling).