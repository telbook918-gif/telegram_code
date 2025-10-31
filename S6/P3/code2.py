# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("self_bot", api_id=123456, api_hash="abcdef123456")

# @app.on_message: هندلر. filters.text & (private | group): متن در DM یا گروه‌ها (| OR).
@app.on_message(filters.text & (filters.private | filters.group))
async def save_important(client, message):
    if "مهم" in message.text.lower():  # چک case-insensitive.
        # message.forward("me"): پیام رو به Saved Messages ("me") فوروارد می‌کنه.
        await message.forward("me")
        await message.reply("پیام مهم تو پیام‌های ذخیره‌شده بکاپ شد!")  # reply: پاسخ به چت.

app.run()  # self-bot رو استارت می‌زنه (polling).