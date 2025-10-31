# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# dotenv: load_dotenv برای لود متغیرهای محیطی از .env.
from dotenv import load_dotenv
# os: برای دسترسی به متغیرهای محیطی.
import os

load_dotenv()  # .env رو لود می‌کنه (API_KEYها رو در .env بذار، مثل API_ID=123...).

# Client: ربات رو می‌سازه. os.getenv: مقدار متغیر محیطی رو برمی‌گردونه (اگر نباشه None).
app = Client(
    "my_bot",
    api_id=os.getenv("API_ID"),
    api_hash=os.getenv("API_HASH"),
    bot_token=os.getenv("BOT_TOKEN")
)

# @app.on_message: هندلر پیام. filters.command("start"): فقط /start.
@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply("خوش اومدی! تنظیمات از .env لود شد.")  # reply: پاسخ به چت.

app.run()  # ربات رو استارت می‌زنه (polling).