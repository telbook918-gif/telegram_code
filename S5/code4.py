# ایمپورت pyrogram: Client برای self-bot، filters برای فیلترها.
from pyrogram import Client, filters
# os: برای مدیریت فایل‌ها.
import os

# Client: self-bot می‌سازه (بدون bot_token). api_id و api_hash واقعی از my.telegram.org بذار.
# هشدار: self-bot خلاف قوانین تلگرام، حساب ممکنه بن بشه!
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890")
print("1")  # تست: پرینت 1 موقع استارت.

# @app.on_message: هندلر. filters.photo | filters.video: عکس یا ویدیو (| عملگر OR).
@app.on_message(filters.photo | filters.video)
async def backup_media(client, message):
    print("2")  # تست: پرینت 2 موقع دریافت رسانه.
    # media: استخراج شیء رسانه (اولویت photo > video).
    media = message.photo or message.video
    file_id = media.file_id  # file_id: شناسه رسانه در تلگرام.
    # message.forward("me"): رسانه رو به Saved Messages فوروارد می‌کنه.
    await message.forward("me")
    # os.makedirs: دایرکتوری "backup" رو می‌سازه (exist_ok=True: اگر باشه، OK).
    os.makedirs("backup", exist_ok=True)
    # دانلود با نام سفارشی بر اساس نوع.
    if message.photo:
        file_name = f"backup/photo_{message.id}.jpg"
    else:  # video
        file_name = f"backup/video_{message.id}.mp4"
    # client.download_media: رسانه رو دانلود و به مسیر ذخیره می‌کنه (path برمی‌گردونه).
    file_path = await client.download_media(file_id, file_name=file_name)
    await message.reply(f"رسانه بکاپ شد تو پیام‌های ذخیره‌شده و مسیر: {file_path}")  # reply: تأیید به کاربر.

app.run()  # self-bot رو استارت می‌زنه (polling).