# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("self_bot", api_id=123456, api_hash="abcdef123456")

# @app.on_message: هندلر. filters.text & filters.private: متن در DMها (& AND).
@app.on_message(filters.text & filters.private)
async def auto_reply(client, message):
    if "سلام" in message.text.lower():  # چک case-insensitive.
        await message.reply("سلام! الان مشغولم، بعداً پیام می‌دم.")  # reply: پاسخ به چت.
    elif "فوری" in message.text.lower():
        await message.reply("اوکی، این فوریه! یه لحظه صبر کن.")

# @app.on_message: هندلر. filters.text & (private | group): متن در DM/گروه (| OR). group=1: اولویت پایین‌تر (بعد از هندلرهای قبلی).
@app.on_message(filters.text & (filters.private | filters.group), group=1)
async def save_important(client, message):
    if "مهم" in message.text.lower():
        await message.forward("me")  # forward: به Saved Messages.
        await message.reply("پیام مهم تو پیام‌های ذخیره‌شده بکاپ شد!")

# @app.on_message: هندلر. filters.mentioned & filters.group: منشن در گروه‌ها (& AND).
@app.on_message(filters.mentioned & filters.group)
async def mention_alert(client, message):
    # client.send_message: به "me" (Saved Messages) ارسال می‌کنه. message.chat.title/text: عنوان/متن.
    await client.send_message(
        "me",
        f"تو گروه {message.chat.title} منشن شدی!\nپیام: {message.text}"
    )

app.run()  # self-bot رو استارت می‌زنه (polling).