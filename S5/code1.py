# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("media"): فقط /media.
@app.on_message(filters.command("media"))
async def send_media(client, message):
    # client.send_photo: عکس رو با chat_id, path فایل محلی، caption ارسال می‌کنه.
    await client.send_photo(message.chat.id, "phot1.png", caption="این یه عکس قشنگه!")
    # client.send_video: ویدیو رو ارسال می‌کنه (path محلی، caption).
    await client.send_video(message.chat.id, "video.mp4", caption="یه ویدئوی باحال!")
    # client.send_document: فایل رو ارسال می‌کنه (path محلی، caption).
    await client.send_document(message.chat.id, "file.pdf", caption="یه فایل PDF!")
    # client.send_audio: صوت رو ارسال می‌کنه (path محلی، caption).
    await client.send_audio(message.chat.id, "song.mp3", caption="یه آهنگ خفن!")

app.run()  # ربات رو استارت می‌زنه (polling).