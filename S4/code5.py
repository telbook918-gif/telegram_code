# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("info"): فقط /info.
@app.on_message(filters.command("info"))
async def get_user_info(client, message):
    # client.get_users(id): اطلاعات کاربر رو با آیدی می‌گیره (User object برمی‌گردونه).
    user = await client.get_users(message.from_user.id)
    # user.first_name/id/username: ویژگی‌های User (username or 'نداره': اگر None باشه، متن جایگزین).
    await message.reply(
        f"اسم: {user.first_name}\n"
        f"آیدی: {user.id}\n"
        f"نام کاربری: {user.username or 'نداره'}"
    )

app.run()  # ربات رو استارت می‌زنه (polling).