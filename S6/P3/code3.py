# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("self_bot", api_id=123456, api_hash="abcdef123456")

# @app.on_message: هندلر. filters.mentioned & filters.group: فقط منشن در گروه‌ها (& AND).
@app.on_message(filters.mentioned & filters.group)
async def mention_alert(client, message):
    # client.send_message: پیام رو به chat_id ("me": Saved Messages) ارسال می‌کنه.
    # message.chat.title/text: عنوان گروه و متن پیام.
    await client.send_message(
        "me",
        f"تو گروه {message.chat.title} منشن شدی!\nپیام: {message.text}"
    )

app.run()  # self-bot رو استارت می‌زنه (polling).