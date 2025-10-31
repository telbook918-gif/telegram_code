# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineKeyboardMarkup برای کیبورد اینلاین، InlineKeyboardButton برای دکمه‌ها.
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
# pyrogram.enums: ParseMode برای فرمت متن (HTML).
from pyrogram.enums import ParseMode
# wikipediaapi: برای دسترسی به API ویکی‌پدیا (جستجو/خلاصه صفحات).
import wikipediaapi
# googleapiclient.discovery: build برای ساخت سرویس API (مثل YouTube Data API).
from googleapiclient.discovery import build
# html: escape برای فرار از کاراکترهای HTML (امنیت متن).
import html

YOUTUBE_API_KEY = "YOUR_YOUTUBE_API_KEY"  # کلید API یوتیوب (از console.developers.google.com بگیر).

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("search_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")

# wiki.page: instance Wikipedia با user_agent (شناسایی ربات؛ ایمیل واقعی بذار) و زبان 'fa' (فارسی).
wiki = wikipediaapi.Wikipedia(
    user_agent="SearchBot/1.0 (Contact: yourreal@gmail.com)",
    language="fa"
)
# youtube.build: سرویس YouTube API v3 رو با developerKey می‌سازه (برای search).
youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)

# escape_html: html.escape رو فراخوانی می‌کنه (متن رو از < > & escape می‌کنه، ضد XSS).
def escape_html(text):
    return html.escape(text)

# @app.on_message: هندلر. filters.command("search"): فقط /search.
@app.on_message(filters.command("search"))
async def search_wiki(client, message):
    if len(message.text.split()) < 2:
        await message.reply("یه کلمه بنویس! مثال: /search پایتون")
        return
    query = " ".join(message.text.split()[1:])
    try:
        # wiki.page: صفحه ویکی رو با query می‌گیره (Page object).
        page = wiki.page(query)
        if page.exists():  # page.exists(): True اگر صفحه وجود داشته باشه.
            # page.summary: خلاصه متن ([:400] + "...": کوتاه کردن).
            summary = page.summary[:400] + "..." if len(page.summary) > 400 else page.summary
            # InlineKeyboardMarkup: کیبورد از ردیف‌های دکمه می‌سازه. InlineKeyboardButton: دکمه با url/callback_data.
            buttons = InlineKeyboardMarkup([
                [InlineKeyboardButton("مشاهده مقاله", url=page.fullurl)],  # url: لینک خارجی.
                [InlineKeyboardButton("جستجوی ویدئو", callback_data=f"youtube_{query}")]  # callback_data: داده برگشتی.
            ])
            title_escaped = escape_html(page.title)
            summary_escaped = escape_html(summary)
            # page.title/fullurl: عنوان و لینک کامل. ParseMode.HTML: فرمت HTML (b برای بولد).
            await message.reply(f"<b>{title_escaped}</b>\n{summary_escaped}", reply_markup=buttons, parse_mode=ParseMode.HTML)
        else:
            await message.reply(f"چیزی درباره '{query}' پیدا نشد.")
    except Exception as e:
        print(f"Wiki Full error: {type(e).__name__}: {str(e)}")
        await message.reply(f"خطا در جستجو: {str(e)}")

# @app.on_message: هندلر. filters.command("youtube"): فقط /youtube.
@app.on_message(filters.command("youtube"))
async def search_youtube(client, message):
    if len(message.text.split()) < 2:
        await message.reply("یه کلمه بنویس! مثال: /youtube آموزش پایتون")
        return
    query = " ".join(message.text.split()[1:])
    try:
        # youtube.search().list: درخواست جستجو YouTube (q: query، part: snippet برای عنوان/توضیح، maxResults=1، type="video").
        request = youtube.search().list(
            q=query, 
            part="snippet", 
            maxResults=1,
            type="video"
        )
        # request.execute: درخواست رو اجرا و response dict برمی‌گردونه.
        response = request.execute()
        print(f"YouTube response: {response}")
        if response.get("items"):
            video = response["items"][0]
            if 'videoId' in video['id'] and video['id']['kind'] == 'youtube#video':
                video_url = f"https://www.youtube.com/watch?v={video['id']['videoId']}"
                # video['snippet']['title']: عنوان ویدیو ([:100] + "...": کوتاه کردن).
                title = video['snippet']['title'][:100] + "..." if len(video['snippet']['title']) > 100 else video['snippet']['title']
                title_escaped = escape_html(title)
                await message.reply(f"<b>{title_escaped}</b>\nلینک: {video_url}", parse_mode=ParseMode.HTML)
            else:
                await message.reply(f"ویدیویی مناسب برای '{query}' پیدا نشد.")
        else:
            await message.reply(f"ویدیویی برای '{query}' پیدا نشد.")
    except Exception as e:
        print(f"YouTube Full error: {type(e).__name__}: {str(e)}")
        await message.reply(f"خطا در جستجوی یوتیوب: {str(e)}")

# @app.on_callback_query: هندلر برای کلیک دکمه‌های اینلاین.
@app.on_callback_query()
async def handle_button(client, callback_query):
    if callback_query.data.startswith("youtube_"):
        query = callback_query.data.replace("youtube_", "")
        try:
            # مشابه بالا: youtube.search().list و execute برای جستجو ویدیو.
            request = youtube.search().list(
                q=query, 
                part="snippet", 
                maxResults=1,
                type="video"
            )
            response = request.execute()
            print(f"Callback YouTube response: {response}")
            if response.get("items"):
                video = response["items"][0]
                if 'videoId' in video['id'] and video['id']['kind'] == 'youtube#video':
                    video_url = f"https://www.youtube.com/watch?v={video['id']['videoId']}"
                    title = video['snippet']['title'][:100] + "..." if len(video['snippet']['title']) > 100 else video['snippet']['title']
                    title_escaped = escape_html(title)
                    await callback_query.message.reply(f"<b>{title_escaped}</b>\nلینک: {video_url}", parse_mode=ParseMode.HTML)
                else:
                    await callback_query.message.reply(f"ویدیویی مناسب برای '{query}' پیدا نشد.")
            else:
                await callback_query.message.reply(f"ویدیویی برای '{query}' پیدا نشد.")
        except Exception as e:
            print(f"Callback Full error: {type(e).__name__}: {str(e)}")
            await callback_query.message.reply(f"خطا: {str(e)}")
        finally:
            # callback_query.answer: loading رو می‌بنده (پاپ‌آپ خالی).
            await callback_query.answer()

# if __name__ == "__main__": فقط اگر مستقیم اجرا بشه، run کنه.
if __name__ == "__main__":
    app.run()  # ربات رو استارت می‌زنه (polling).