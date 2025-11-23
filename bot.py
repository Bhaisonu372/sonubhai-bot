from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8338780042:AAEIIIG3XsGbh4hxIY6mt5ss6itMU14XmE0"

URL1 = "https://t.me/Earning_Zone_Master2024"
URL2 = "https://t.me/OPLootersOfficial"
BOT_USER = "SonuBhai_YTBot"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💰 Earning Zone", url=URL1)],
        [InlineKeyboardButton("🎁 OP Looters Official", url=URL2)],
        [InlineKeyboardButton("🤖 Sonu Bhai Bot", url=f"https://t.me/{BOT_USER}")]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_photo(
        photo="https://i.ibb.co/kgWcnWn9/Grid-Art-20251123-184043343.jpg",
        caption="👋 **Welcome to Sonu Bhai Bot!**\n\n👇 Neeche diye gaye buttons se join kare:",
        reply_markup=reply_markup
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
