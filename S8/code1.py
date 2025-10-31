# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# requests: کتابخانه برای درخواست HTTP (get برای API call).
import requests

# Client: ربات رو می‌سازه. api_id/hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("dollar_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")
API_KEY = "Api_Key"  # کلید API واقعی از exchangerate-api.com بذار.

# @app.on_message: هندلر. filters.command("dollar"): فقط /dollar.
@app.on_message(filters.command("dollar"))
async def get_dollar_price(client, message):
    try:
        # f-string: URL API با API_KEY. requests.get: درخواست GET و json() برای parse پاسخ به dict.
        url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"
        response = requests.get(url).json()
        usd_to_irr = response["conversion_rates"]["IRR"]  # استخراج نرخ IRR از dict.
        await message.reply(f"قیمت دلار: {usd_to_irr:.2f} تومان")  # reply: پاسخ با فرمت 2 رقم اعشار.
    except Exception as e:  # Exception: هندل کلی خطاها (مثل API error یا شبکه).
        await message.reply(f"خطا: {str(e)}")

app.run()  # ربات رو استارت می‌زنه (polling).