import logging
import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

# 1. Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Твой токен бота
TOKEN = "8963564857:AAH3rLETsdnUCqRlHaU8DikNY2Tsfqrkfkg"

# ID твоего чата для автоматической рассылки
CHAT_ID = -1004497685950


# Функция отправки времени (для авто-рассылки и команды)
async def send_time_message(context: ContextTypes.DEFAULT_TYPE, chat_id: int):
    now = datetime.datetime.now()
    time_str = now.strftime("%H:%M")
    date_str = now.strftime("%d.%m.%Y")

    response_text = f"🕒 Автоматическое время (Каждый час): **{time_str}**\n📅 Дата: {date_str}"
    await context.bot.send_message(chat_id=chat_id, text=response_text, parse_mode='Markdown')


# Задача для планировщика (вызывается каждый час)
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


# Функция, которая настраивает периодические задачи при запуске бота
async def post_init(application):
    # Интервал 3600 секунд = 1 час (первый запуск через 10 секунд после старта)
    application.job_queue.run_repeating(hourly_job, interval=3600, first=10)


# Главная функция запуска
if __name__ == '__main__':
    print("Бот запускается...")
    
    application = ApplicationBuilder().token(TOKEN).post_init(post_init).build()

    # Добавляем обработчики команд
    application.add_handler(CommandHandler('start', start_command))
    application.add_handler(CommandHandler('oclock', oclock_command))

    print("Бот работает!")
    application.run_polling()
    
