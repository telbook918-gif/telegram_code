# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("group_info") & filters.group: فقط /group_info در گروه‌ها.
@app.on_message(filters.command("group_info") & filters.group)
async def get_group_info(client, message):
    # client.get_chat(id): اطلاعات چت رو می‌گیره (Chat object با title, id, members_count).
    chat = await client.get_chat(message.chat.id)
    await message.reply(
        f"اسم گروه: {chat.title}\n"
        f"آیدی گروه: {chat.id}\n"
        f"تعداد اعضا: {chat.members_count}"
    )  # reply: اطلاعات رو به عنوان پاسخ ارسال می‌کنه.

app.run()  # ربات رو استارت می‌زنه (polling).