# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.text & filters.private: فقط متن در DMها.
@app.on_message(filters.text & filters.private)
async def reply_text(client, message):
    await message.reply("شما یه پیام متنی فرستادید! ")  # reply: پاسخ به چت.

app.run()  # ربات رو استارت می‌زنه (polling).

