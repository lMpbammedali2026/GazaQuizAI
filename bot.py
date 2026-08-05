from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8863891070:AAHx1XTOGn-euGpRYYxnEy_GIPoDd4edNRU"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🇵🇸 أهلاً بك في بوت مسابقات فلسطين وغزة!\n\nاكتب /quiz لبدء السؤال."
    )

async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❓ السؤال:\nما هي عاصمة فلسطين؟"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("quiz", quiz))

app.run_polling()
