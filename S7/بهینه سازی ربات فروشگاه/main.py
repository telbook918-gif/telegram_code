# ایمپورت pyrogram: Client برای ربات، filters برای فیلترها.
from pyrogram import Client, filters
# pyrogram.types: InlineKeyboardMarkup برای کیبورد اینلاین، InlineKeyboardButton برای دکمه‌ها.
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
# config: BOT_TOKEN/API_HASH/API_ID/PRODUCTS از فایل config (تنظیمات API و محصولات).
from config import BOT_TOKEN, API_HASH, API_ID, PRODUCTS
# data_base: init_cart_db/add_to_cart/get_cart/clear_cart از فایل data_base (مدیریت DB سبد خرید).
from data_base import init_cart_db, add_to_cart, get_cart, clear_cart

# Client: ربات رو می‌سازه (api_id/hash از my.telegram.org، bot_token از BotFather واقعی بذار).
app = Client("shop_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

init_cart_db()  # جدول DB سبد خرید رو اولیه‌سازی می‌کنه.

# @app.on_message: هندلر. filters.command("products"): فقط /products.
@app.on_message(filters.command("products"))
async def show_products(client, message):
    # list comprehension: buttons رو از PRODUCTS می‌سازه (دکمه با نام/قیمت، callback_data="add_{pid}").
    buttons = [
        [InlineKeyboardButton(f"{p['name']} ({p['price']} تومان)", callback_data=f"add_{pid}")]
        for pid, p in PRODUCTS.items()
    ]
    # InlineKeyboardMarkup: کیبورد از ردیف‌های دکمه می‌سازه.
    await message.reply("محصولات ما:", reply_markup=InlineKeyboardMarkup(buttons))  # reply_markup: کیبورد اضافه می‌کنه.

# @app.on_callback_query: هندلر برای کلیک دکمه‌های اینلاین.
@app.on_callback_query()
async def handle_cart(client, callback_query):
    user_id = callback_query.from_user.id  # callback_query.from_user.id: آیدی کاربر کلیک‌کننده.
    if callback_query.data.startswith("add_"):
        product_id = callback_query.data.split("_")[1]  # split: استخراج pid.
        add_to_cart(user_id, product_id)  # تابع سفارشی: pid رو به سبد DB اضافه می‌کنه.
        await callback_query.message.reply(f"{PRODUCTS[product_id]['name']} به سبد خرید اضافه شد!")  # reply: تأیید به پیام اصلی.
    elif callback_query.data == "pay":
        cart_items = get_cart(user_id)  # تابع سفارشی: سبد رو از DB برمی‌گردونه (dict pid:qty).
        if cart_items:
            # sum: جمع قیمت * تعداد با generator.
            total = sum(PRODUCTS[pid]["price"] * qty for pid, qty in cart_items)
            await callback_query.message.reply(f"پرداخت {total} تومان شبیه‌سازی شد!")
            clear_cart(user_id)  # تابع سفارشی: سبد رو از DB پاک می‌کنه.
        else:
            await callback_query.message.reply("سبد خرید خالیه!")

# @app.on_message: هندلر. filters.command("cart"): فقط /cart.
@app.on_message(filters.command("cart"))
async def show_cart(client, message):
    user_id = message.from_user.id
    cart_items = get_cart(user_id)  # تابع سفارشی: سبد از DB.
    if cart_items:
        total = sum(PRODUCTS[pid]["price"] * qty for pid, qty in cart_items)
        # join: نام + تعداد با \n.
        items = "\n".join(f"{PRODUCTS[pid]['name']} (تعداد: {qty})" for pid, qty in cart_items)
        # InlineKeyboardMarkup: کیبورد با دکمه پرداخت (callback_data="pay").
        buttons = InlineKeyboardMarkup([[InlineKeyboardButton("پرداخت", callback_data="pay")]])
        await message.reply(f"سبد خرید:\n{items}\nجمع: {total} تومان", reply_markup=buttons)
    else:
        await message.reply("سبد خرید خالیه!")

app.run()  # ربات رو استارت می‌زنه (polling).