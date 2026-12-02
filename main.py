import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# حط هنا التوكن بتاع البوت من BotFather
TOKEN = "9041330106:AAF8yXYCPNlfs1223F_ExxNNUKAIyX1Ut_4"

CHANNEL1 = "@Tamweel1VIP1"
CHANNEL1_LINK = "https://t.me/Tamweel1VIP1"
CHANNEL2 = "@moveon_bot2026"
CHANNEL2_LINK = "https://t.me/moveon_bot2026"

logging.basicConfig(level=logging.INFO)

async def is_subscribed(context, user_id, channel):
    try:
        member = await context.bot.get_chat_member(channel, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 اشترك في قناة البوت", url=CHANNEL1_LINK)],
        [InlineKeyboardButton("تحقق ✅", callback_data="check1")]
    ]
    await update.message.reply_text(
        "برجاء الاشتراك في قناة البوت",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def show_channel2(query):
    keyboard = [
        [InlineKeyboardButton("📢 اشترك في قناة الاكتمالات", url=CHANNEL2_LINK)],
        [InlineKeyboardButton("تحقق ✅", callback_data="check2")]
    ]
    await query.edit_message_text(
        "برجاء الاشتراك في قناة الاكتمالات",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def show_main_menu(query):
    keyboard = [
        [InlineKeyboardButton("حسابي 📧", callback_data="my_account")],
        [InlineKeyboardButton("تجميع النقاط 📥", callback_data="collect_points")],
        [InlineKeyboardButton("تمويل قناتك او مجموعتك 📈", callback_data="funding")],
        [InlineKeyboardButton("دعوه اصدقاء 👥", callback_data="invite")],
        [InlineKeyboardButton("الهديه اليوميه 🎁", callback_data="daily_gift")],
    ]
    await query.edit_message_text(
        "مرحبا بك في بوت تمويل VIP\nاختر من القائمة ادناه للمتابعة:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id

    if query.data == "check1":
        if await is_subscribed(context, user_id, CHANNEL1):
            await show_channel2(query)
        else:
            await query.answer("لسه مش مشترك في القناة الاولى، اشترك الاول ❌", show_alert=True)

    elif query.data == "check2":
        if await is_subscribed(context, user_id, CHANNEL2):
            await show_main_menu(query)
        else:
            await query.answer("لسه مش مشترك في قناة الاكتمالات، اشترك الاول ❌", show_alert=True)

    elif query.data == "my_account":
        await query.answer("قسم حسابي - قريبا هنكمله مع بعض 📧", show_alert=True)
    elif query.data == "collect_points":
        await query.answer("قسم تجميع النقاط - قريبا هنكمله مع بعض 📥", show_alert=True)
    elif query.data == "funding":
        await query.answer("قسم تمويل قناتك او مجموعتك
