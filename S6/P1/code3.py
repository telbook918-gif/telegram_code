# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

BANNED_WORDS = ["فروش", "تبلیغ"]  # لیست کلمات ممنوعه.

# @app.on_message: هندلر. filters.text & filters.group: متن در گروه‌ها (& AND).
@app.on_message(filters.text & filters.group)
async def filter_spam(client, message):
    # any(...): True اگر هر word در lower(text) باشه (generator expression برای چک).
    # message.entities: entityهای متن (مثل لینک/بولد؛ اگر باشه، اسپم فرض).
    if any(word in message.text.lower() for word in BANNED_WORDS) or message.entities:
        await message.delete()  # message.delete: پیام رو حذف می‌کنه (ربات ادمین باشه).
        # client.send_message: پیام هشدار رو به chat_id ارسال می‌کنه (بدون reply).
        await client.send_message(message.chat.id, "پیام اسپم پاک شد!")
    else:
        await message.reply("پیام اوکیه!")  # reply: پاسخ به چت.

app.run()  # ربات رو استارت می‌زنه (polling).