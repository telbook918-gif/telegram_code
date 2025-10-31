# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.group & filters.mentioned: فقط منشن در گروه‌ها.
@app.on_message(filters.group & filters.mentioned)
async def mention_alert(client, message):
    # client.send_message: پیام رو به آیدی خاص (مثل @YourID) ارسال می‌کنه.
    # message.chat.title/text: عنوان گروه و متن پیام.
    await client.send_message(
        "@YourID",  # آیدی مقصد رو با آیدی واقعی جایگزین کن.
        f"شما تو گروه {message.chat.title} منشن شدید!\nپیام: {message.text}"
    )

app.run()  # ربات رو استارت می‌زنه (polling).