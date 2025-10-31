# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
app = Client("my_self_bot", api_id=21612565, api_hash="d5c851ae1170ac168f6ac04ad085da12")

# @app.on_message: هندلر. filters.text & (filters.private | filters.group): متن در DM یا گروه‌ها (| عملگر OR).
@app.on_message(filters.text & (filters.private | filters.group))
async def filter_important(client, message):
    if "مهم" in message.text:  # چک substring در متن.
        await message.forward("me")  # forward: پیام رو به Saved Messages ("me") فوروارد می‌کنه.
        await message.reply("این پیام مهم ذخیره شد!")  # reply: پاسخ به چت.

app.run()  # self-bot رو استارت می‌زنه (polling).