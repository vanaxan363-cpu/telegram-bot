import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Load environment variables
load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

# Start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /start command"""
    await update.message.reply_text(
        "سڵاو! 👋\n\nبەخێر بێیت لە Telegram Bot!\n\n"
        "فرمانەکان:\n"
        "/start - دەستپێکردن\n"
        "/help - یارمەتی\n"
        "/send - نێریندن بۆ چەناڵ"
    )

# Help command handler
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /help command"""
    await update.message.reply_text(
        "یارمەتی 📚\n\n"
        "ئەم bot دەتوانێت:\n"
        "✅ پەیام وەربگرێت\n"
        "✅ پەیام نێری بۆ چەناڵ\n"
        "✅ فرمانەکان پێشکەش بکات"
    )

# Send command handler
async def send(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /send command"""
    try:
        if not context.args:
            await update.message.reply_text("تکایە پەیام بنووسە:\n/send <پەیام>")
            return
        
        message_text = " ".join(context.args)
        await context.bot.send_message(
            chat_id=CHANNEL_ID,
            text=f"📨 پەیامی نوێ:\n\n{message_text}"
        )
        await update.message.reply_text("✅ پەیام بە سەرکەوتی نێرا!")
    except Exception as e:
        await update.message.reply_text(f"❌ هەڵە: {str(e)}")

# Main function
def main() -> None:
    """Start the bot"""
    application = Application.builder().token(TOKEN).build()

    # Add command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("send", send))

    # Start polling
    print("🤖 Bot چالاک کرا...")
    application.run_polling()

if __name__ == "__main__":
    main()
