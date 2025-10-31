# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineKeyboardMarkup برای کیبورد اینلاین، InlineKeyboardButton برای دکمه‌ها.
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Client: ربات رو می‌سازه. api_id و api_hash از my.telegram.org، bot_token از BotFather (واقعی‌ها رو بذار).
app = Client("shop_bot", api_id=123456789, api_hash="123456789:ABCDEFabcdef1234567890", bot_token="243536:1223-y48df9whsdf6")
PRODUCTS = {  # dict: محصولات با pid کلید، dict جزئیات (name/price).
    "p1": {"name": "کتاب پایتون", "price": 100000},
    "p2": {"name": "دوره برنامه‌نویسی", "price": 500000}
}
cart = {}  # dict: سبد خرید هر کاربر (user_id: لیست pidها؛ در حافظه، برای تولید DB استفاده کن).

# @app.on_message: هندلر. filters.command("products"): فقط /products.
@app.on_message(filters.command("products"))
async def show_products(client, message):
    # list comprehension: buttons رو از PRODUCTS می‌سازه (دکمه با نام/قیمت، callback_data="add_{pid}").
    buttons = [
        [InlineKeyboardButton(f"{p['name']} ({p['price']} تومان)", callback_data=f"add_{pid}")]
        for pid, p in PRODUCTS.items()
    ]
    await message.reply("محصولات ما:", reply_markup=InlineKeyboardMarkup(buttons))  # reply_markup: کیبورد اضافه می‌کنه.

# @app.on_callback_query: هندلر برای کلیک دکمه‌های اینلاین.
@app.on_callback_query()
async def handle_cart(client, callback_query):
    user_id = callback_query.from_user.id  # callback_query.from_user.id: آیدی کاربر کلیک‌کننده.
    if callback_query.data.startswith("add_"):
        product_id = callback_query.data.split("_")[1]  # split: استخراج pid از "add_p1".
        if user_id not in cart:
            cart[user_id] = []  # dict[user_id]: لیست pidها اگر نباشه، خالی بساز.
        cart[user_id].append(product_id)  # append: pid رو به سبد اضافه می‌کنه.
        await callback_query.message.reply(f"{PRODUCTS[product_id]['name']} به سبد خرید اضافه شد!")  # reply: تأیید به پیام اصلی.

# @app.on_message: هندلر. filters.command("cart"): فقط /cart.
@app.on_message(filters.command("cart"))
async def show_cart(client, message):
    user_id = message.from_user.id
    if user_id in cart and cart[user_id]:  # چک سبد وجود و غیرخالی.
        total = sum(PRODUCTS[pid]["price"] for pid in cart[user_id])  # sum: جمع قیمت‌ها با generator.
        items = "\n".join(PRODUCTS[pid]["name"] for pid in cart[user_id])  # join: نام‌ها با \n.
        await message.reply(f"سبد خرید:\n{items}\nجمع: {total} تومان")
    else:
        await message.reply("سبد خرید خالیه!")

app.run()  # ربات رو استارت می‌زنه (polling).