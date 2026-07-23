import logging
import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler
from apscheduler.schedulers.asyncio import AsyncIOScheduler  # Планировщик задач

# 1. Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Твой токен бота
TOKEN = "8963564857:AAH3rLETsdnUCqRlHaU8DikNY2Tsfqrkfkg"

# ID твоего чата для автоматической рассылки
CHAT_ID = -1004497685950


# Функция отправки времени
async def send_time_message(context: ContextTypes.DEFAULT_TYPE, chat_id: int):
    now = datetime.datetime.now()
    time_str = now.strftime("%H:%M")
    date_str = now.strftime("%d.%m.%Y")

    response_text = f"🕒 Автоматическое время (Каждый час): **{time_str}**\n📅 Дата: {date_str}"
    await context.bot.send_message(chat_id=chat_id, text=response_text, parse_mode='Markdown')


# Автоматическая задача, которая срабатывает каждый час
async def hourly_job(context: ContextTypes.DEFAULT_TYPE):
    await send_time_message(context, CHAT_ID)


# Команда /start
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я O-clock-bot. Я умею присылать время сам каждый час или по команде /oclock."
    )


# Команда /oclock
async def oclock_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.datetime.now()
    time_str = now.strftime("%H:%M")
    date_str = now.strftime("%d.%m.%Y")

    response_text = f"🕒 Точное время: **{time_str}**\n📅 Дата: {date_str}"
    await update.message.reply_text(response_text, parse_mode='Markdown')


# Главная функция запуска
if __name__ == '__main__':
    print("Бот запускается...")
    
    application = ApplicationBuilder().token(TOKEN).build()

    # Добавляем обработчики команд
    application.add_handler(CommandHandler('start', start_command))
    application.add_handler(CommandHandler('oclock', oclock_command))

    # Настраиваем планировщик на отправку каждый час
    scheduler = AsyncIOScheduler()
    scheduler.add_job(hourly_job, 'interval', hours=1, args=[application])
    scheduler.start()

    print("Бот работает и планировщик запущен!")
    application.run_polling()
    
