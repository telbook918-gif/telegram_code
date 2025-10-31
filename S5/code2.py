# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# os: برای مدیریت فایل‌ها و دایرکتوری‌ها.
import os

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.photo | filters.video | filters.document: هر رسانه (عکس/ویدیو/فایل) (| عملگر OR).
@app.on_message(filters.photo | filters.video | filters.document)
async def download_media(client, message):
    # media: استخراج شیء رسانه از پیام (اولویت: photo > video > document).
    media = message.photo or message.video or message.document
    if not media:
        await message.reply("هیچ رسانه‌ای پیدا نشد!")
        return

    file_id = media.file_id  # file_id: شناسه منحصربه‌فرد رسانه در تلگرام.

    # os.makedirs: دایرکتوری "downloads" رو می‌سازه (exist_ok=True: اگر وجود داشته باشه، خطا نده).
    os.makedirs("downloads", exist_ok=True)

    file_extension = ""
    if message.photo:
        file_extension = ".jpg"  # پیش‌فرض برای عکس
    elif message.video:
        file_extension = ".mp4"  # پیش‌فرض برای ویدیو
    elif message.document:
        # os.path.splitext: extension رو از file_name استخراج می‌کنه (یا .pdf پیش‌فرض).
        file_extension = os.path.splitext(media.file_name or "")[1] or ".pdf"
    
    default_filename = f"{message.id}{file_extension}"  # نام فایل با آیدی پیام + extension.
    file_name = f"downloads/{default_filename}"
    
    try:
        # client.download_media: رسانه رو با file_id دانلود می‌کنه و به مسیر محلی ذخیره می‌کنه (path برمی‌گردونه).
        file_path = await client.download_media(file_id, file_name=file_name)
        await message.reply(f"رسانه ذخیره شد تو: {file_path}")
    except Exception as e:  # Exception: هندل کلی خطاها.
        await message.reply(f"خطا در دانلود: {str(e)}")

# if __name__ == "__main__": فقط اگر مستقیم اجرا بشه، run کنه (برای import ایمن).
if __name__ == "__main__":
    app.run()  # ربات رو استارت می‌زنه (polling).