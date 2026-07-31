from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ==========================
# BOT TOKEN
# ==========================
TOKEN = "8684714309:AAH6LZtZJBt1f3LVYIp0YP43MDysSI1uu-c"

# Channels
CHANNEL_1 = "@linkdshjfjgkg"
CHANNEL_2 = "@gamerhub8"

# Final link
FINAL_LINK = "https://t.me/hejejejsbw"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 Join Channel 1", url="https://t.me/linkdshjfjgkg")],
        [InlineKeyboardButton("📢 Join Channel 2", url="https://t.me/gamerhub8")],
        [InlineKeyboardButton("✅ Verify", callback_data="verify")]
    ]

    await update.message.reply_text(
        "👋 Welcome!\n\n"
        "Pehle dono channels join karo.\n"
        "Uske baad Verify button dabao.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def verify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    try:
        member1 = await context.bot.get_chat_member(CHANNEL_1, user_id)
        member2 = await context.bot.get_chat_member(CHANNEL_2, user_id)

        ok1 = member1.status in ["member", "administrator", "creator"]
        ok2 = member2.status in ["member", "administrator", "creator"]

        if ok1 and ok2:
            await query.message.reply_text(
                f"✅ Verification Successful!\n\n🔗 Main Link:\n{FINAL_LINK}"
            )
        else:
            await query.message.reply_text(
                "❌ Pehle dono channels join karo, phir Verify dabao."
            )

    except Exception:
        await query.message.reply_text(
            "⚠️ Verification error.\n\n"
            "Bot ko dono channels ka Admin banao aur usernames check karo."
           )
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(verify))

print("Kirmada Bot is Running...")
app.run_polling()
