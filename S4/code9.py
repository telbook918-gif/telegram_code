# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineKeyboardMarkup برای کیبورد اینلاین، InlineKeyboardButton برای دکمه‌ها.
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("menu"): فقط /menu.
@app.on_message(filters.command("menu"))
async def show_menu(client, message):
    # reply_markup: کیبورد اینلاین رو به پیام اضافه می‌کنه.
    # InlineKeyboardMarkup: کیبورد از ردیف‌های دکمه می‌سازه. InlineKeyboardButton: دکمه با callback_data (داده برگشتی موقع کلیک).
    await message.reply(
        "یه گزینه انتخاب کن:",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("اخبار", callback_data="news")],
            [InlineKeyboardButton("آب‌وهوا", callback_data="weather")]
        ])
    )

# @app.on_callback_query: هندلر برای کلیک دکمه‌های اینلاین.
@app.on_callback_query()
async def handle_button(client, callback_query):
    # callback_query.data: داده callback از دکمه (مثل "news").
    # callback_query.message.reply: reply به پیام اصلی.
    if callback_query.data == "news":
        await callback_query.message.reply("می‌خوای اخبار چی رو بدونی؟")
    elif callback_query.data == "weather":
        await callback_query.message.reply("اسم شهرت رو بگو تا وضعیت آب‌وهوا رو بگم!")

app.run()  # ربات رو استارت می‌زنه (polling).