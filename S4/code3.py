# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineQueryResultArticle برای نتیجه مقاله، InputTextMessageContent برای محتوای متن.
from pyrogram.types import InlineQueryResultArticle, InputTextMessageContent

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("my_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# @app.on_inline_query: هندلر برای inline query (وقتی کاربر @bot رو تایپ می‌کنه).
@app.on_inline_query()
async def answer_inline(client, inline_query):
    # inline_query.answer: لیست نتایج inline رو برمی‌گردونه (کاربر می‌تونه انتخاب کنه).
    # InlineQueryResultArticle: نتیجه مقاله با title, description و input_message_content (متن ارسال‌شده موقع انتخاب).
    # InputTextMessageContent: محتوای متن ساده برای نتیجه.
    await inline_query.answer([
        InlineQueryResultArticle(
            title="سلام دنیا!",
            input_message_content=InputTextMessageContent("سلام از ربات من!"),
            description="یه پیام ساده برای حال خوب"
        )
    ])
    
app.run()  # ربات رو استارت می‌زنه (polling).