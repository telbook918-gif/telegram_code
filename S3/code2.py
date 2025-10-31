# ایمپورت pyrogram: Client برای self-bot، filters برای فیلتر پیام‌ها.
from pyrogram import Client, filters

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("my_self_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890")

# @app.on_message: هندلر پیام‌ها. filters.text & filters.private: فقط متن در DMها.
@app.on_message(filters.text & filters.private)
async def auto_reply(client, message):
    if "سلام" in message.text.lower():  # چک case-insensitive برای "سلام".
        await message.reply("سلام! الان مشغولم، بعداً پیام می‌دم.")

app.run()  # self-bot رو استارت می‌زنه (polling).