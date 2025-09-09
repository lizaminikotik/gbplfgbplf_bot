import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

logger = logging.getLogger(__name__)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text.strip()
    if text.lower() == "да":
        await update.message.reply_text("пизда")

def main() -> None:
    # 👇👇👇 СЮДА ВСТАВЬ СВОЙ ТОКЕН ОТ BOTFATHER 👇👇👇
    TOKEN = "7951683506:AAFJWs3iyja5_A8Uj4SRgcljcaESAxJj2G8"

    application = Application.builder().token(TOKEN).build()
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Бот запущен...")
    application.run_polling()

if __name__ == '__main__':
    main()