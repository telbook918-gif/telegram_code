# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.errors: FloodWait برای هندل خطای flood تلگرام (تاخیر اجباری).
from pyrogram.errors import FloodWait
# asyncio: sleep برای تاخیر async (بدون بلاک کردن event loop).
import asyncio

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("spam"): فقط /spam.
@app.on_message(filters.command("spam"))
async def send_spam(client, message):
    try:
        for _ in range(10):  # حلقه: 10 بار تکرار.
            await message.reply("تست پیام")  # reply: پیام پاسخ ارسال می‌کنه.
            await asyncio.sleep(1)  # sleep: 1 ثانیه تاخیر (برای جلوگیری از flood).
    except FloodWait as e:  # FloodWait: exception تلگرام برای rate limit (e.x: ثانیه تاخیر).
        await message.reply(f"صبر کن! {e.x} ثانیه باید منتظر بمونی.")
    except Exception as e:  # Exception: هندل کلی خطاها.
        await message.reply(f"یه خطا پیش اومد: {str(e)}")

app.run()  # ربات رو استارت می‌زنه (polling).