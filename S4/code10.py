# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineQueryResultArticle/InputTextMessageContent برای نتایج inline، InlineKeyboardMarkup/Button برای کیبورد.
from pyrogram.types import InlineQueryResultArticle, InputTextMessageContent, InlineKeyboardMarkup, InlineKeyboardButton

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_inline_query: هندلر برای inline query (وقتی @bot query تایپ می‌شه).
@app.on_inline_query()
async def search_inline(client, inline_query):
    # inline_query.query: متن جستجو (or "بدون جستجو": اگر خالی باشه، پیش‌فرض).
    query = inline_query.query or "بدون جستجو"
    # inline_query.answer: لیست نتایج inline رو برمی‌گردونه.
    # InlineQueryResultArticle: نتیجه مقاله با title/description/input_message_content (متن ارسال‌شده).
    # reply_markup: کیبورد اینلاین اضافه می‌کنه. InlineKeyboardButton: دکمه با callback_data.
    await inline_query.answer([
        InlineQueryResultArticle(
            title=f"جستجو: {query}",
            input_message_content=InputTextMessageContent(f"شما جستجو کردید: {query}"),
            description=f"نتیجه برای {query}",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("جستجوی دوباره", callback_data="search_again")]
            ])
        )
    ])

# @app.on_callback_query: هندلر برای کلیک دکمه‌های اینلاین.
@app.on_callback_query()
async def handle_search(client, callback_query):
    # callback_query.data: داده callback (مثل "search_again").
    if callback_query.data == "search_again":
        if callback_query.message:  # اگر پیام وجود داره، reply به اون.
            await callback_query.message.reply("دوباره جستجو کن با @YourBot")
        else:  # callback_query.answer: پاسخ alert (show_alert=True: popup نشون می‌ده).
            await callback_query.answer("دوباره جستجو کن با @YourBot", show_alert=True)

app.run()  # ربات رو استارت می‌زنه (polling).