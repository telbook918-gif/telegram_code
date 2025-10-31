# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("url_media"): فقط /url_media.
@app.on_message(filters.command("url_media"))
async def send_url_media(client, message):
    # client.send_photo: عکس رو با chat_id، URL مستقیم (یا path محلی)، caption ارسال می‌کنه.
    await client.send_photo(
        message.chat.id,
        "https://mwallpaper.ir/wp-content/uploads/2020/05/%D9%82%D9%885.jpg",
        caption="این عکس از اینترنته!"
    )
    await message.reply("عکس فرستاده شد!")  # reply: پیام تأیید به چت.

app.run()  # ربات رو استارت می‌زنه (polling).