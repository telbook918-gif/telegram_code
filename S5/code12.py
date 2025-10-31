# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه (فقط bot_token از BotFather، api_id/hash اختیاری اگر تنظیم باشه).
app = Client("my_bot",  api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890",bot_token="243536:1223-y48df9whsdf6")

ADMIN_IDS = [1234567890, 1987654321]  # لیست آیدی مدیرا (عدد integer).

# @app.on_message: هندلر. filters.command("admin") & filters.user(ADMIN_IDS): فقط /admin از مدیرا (& عملگر AND).
@app.on_message(filters.command("admin") & filters.user(ADMIN_IDS))
async def admin_only(client, message):
    await message.reply("سلام مدیر! فقط تو و بقیه مدیرا می‌تونید اینو ببینید.")  # reply: پاسخ به چت.

# @app.on_message: هندلر. filters.command("admin"): /admin از غیرمدیرا (اولویت کمتر از هندلر بالا).
@app.on_message(filters.command("admin"))
async def not_admin(client, message):
    await message.reply("متأسفم! فقط مدیرا می‌تونن این دستور رو اجرا کنن.")

app.run()  # ربات رو استارت می‌زنه (polling).