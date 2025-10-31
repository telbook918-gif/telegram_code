# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.text: هر پیام متنی (در هر چت).
@app.on_message(filters.text)
async def message_info(client, message):
    # message.from_user.first_name/id: نام و آیدی فرستنده. message.chat.id: آیدی چت.
    info = (
        f"متن: {message.text}\n"
        f"فرستنده: {message.from_user.first_name} (آیدی: {message.from_user.id})\n"
        f"چت: {message.chat.id}"
    )
    await message.reply(info)  # reply: اطلاعات رو به عنوان پاسخ ارسال می‌کنه.

app.run()  # ربات رو استارت می‌زنه (polling).