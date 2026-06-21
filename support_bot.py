import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# ========== تنظیمات ==========
BOT_TOKEN = "8504189183:AAGQrBe5FKnUXOpTHewwqRvGA2DBpeIyIGU"
ADMIN_CHAT_ID = 1577027029  # آیدی تلگرام شما
# ==============================

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! 👋\n"
        "به پشتیبانی خوش اومدی.\n"
        "پیامت رو بنویس، در اسرع وقت جواب می‌گیری. ✅"
    )

async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    user_id = user.id
    username = f"@{user.username}" if user.username else "بدون یوزرنیم"
    full_name = user.full_name

    await context.bot.send_message(
        chat_id=ADMIN_CHAT_ID,
        text=(
            f"📩 پیام جدید از کاربر:\n"
            f"👤 نام: {full_name}\n"
            f"🆔 یوزرنیم: {username}\n"
            f"🔢 آیدی: `{user_id}`\n\n"
            f"💬 پیام:\n{update.message.text}\n\n"
            f"📤 برای پاسخ از دستور زیر استفاده کن:\n"
            f"`/reply {user_id} پیام شما`"
        ),
        parse_mode="Markdown"
    )

    await update.message.reply_text(
        "✅ پیامت دریافت شد!\nبه زودی پاسخ می‌گیری. 🙏"
    )

async def reply_to_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat_id != ADMIN_CHAT_ID:
        await update.message.reply_text("❌ شما دسترسی ندارید.")
        return

    if len(context.args) < 2:
        await update.message.reply_text(
            "❗ فرمت صحیح:\n`/reply آیدی_کاربر پیام شما`",
            parse_mode="Markdown"
        )
        return

    target_user_id = int(context.args[0])
    message_text = " ".join(context.args[1:])

    try:
        await context.bot.send_message(
            chat_id=target_user_id,
            text=f"📬 پاسخ پشتیبانی:\n\n{message_text}"
        )
        await update.message.reply_text("✅ پیام با موفقیت ارسال شد!")
    except Exception as e:
        await update.message.reply_text(f"❌ خطا در ارسال پیام: {e}")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reply", reply_to_user))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_to_admin))

    print("✅ ربات پشتیبانی فعال شد...")
    app.run_polling()

if __name__ == "__main__":
    main()
