# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineKeyboardMarkup برای کیبورد اینلاین، InlineKeyboardButton برای دکمه‌ها.
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_message: هندلر. filters.command("start"): فقط /start.
@app.on_message(filters.command("start"))
async def start(client, message):
    # message.reply با reply_markup: پیام با کیبورد اینلاین ارسال می‌کنه.
    # InlineKeyboardMarkup: کیبورد رو از لیست ردیف‌ها (هر ردیف لیست دکمه‌ها) می‌سازه.
    # InlineKeyboardButton: دکمه با متن و callback_data (داده‌ای که موقع کلیک برمی‌گرده).
    await message.reply(
        "یه گزینه انتخاب کن:",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("دکمه خوشحال 😊", callback_data="happy")],
            [InlineKeyboardButton("دکمه ناراحت 😢", callback_data="sad")]
        ])
    )

# @app.on_callback_query: هندلر برای کلیک دکمه‌های اینلاین (نه پیام جدید).
async def handle_button(client, callback_query):
    # callback_query.data: داده callback از دکمه (مثل "happy").
    # callback_query.message.reply: reply به پیام اصلی (نه به query).
    if callback_query.data == "happy":
        await callback_query.message.reply("عالی! تو خوشحالی!")
    elif callback_query.data == "sad":
        await callback_query.message.reply("اووه، چرا ناراحتی?")

app.run()  # ربات رو استارت می‌زنه (polling).