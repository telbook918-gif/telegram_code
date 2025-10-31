# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("self_bot", api_id=123456, api_hash="abcdef123456")

# @app.on_message: هندلر. filters.text & filters.private: متن در DMها (& AND).
@app.on_message(filters.text & filters.private)
async def auto_reply(client, message):
    if "سلام" in message.text.lower():  # message.text.lower(): متن رو به حروف کوچک برای چک case-insensitive.
        await message.reply("سلام! الان مشغولم، بعداً پیام می‌دم.")  # reply: پاسخ به چت.
    elif "فوری" in message.text.lower():
        await message.reply("اوکی، این فوریه! یه لحظه صبر کن.")

app.run()  # self-bot رو استارت می‌زنه (polling).