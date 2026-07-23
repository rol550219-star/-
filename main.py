import os
import logging
import datetime
import pytz  # Для корректной работы с часовыми поясами

from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

# 1. Настройка логирования (помогает видеть ошибки в консоли Render)
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# ==========================================================
# 2. ВАЖНО: Вставьте свой токен бота сюда!
# Например: TOKEN = "123456789:ABCdefGhIJKlmNoPQRsTUVwxyZ"
# ==========================================================
TOKEN = "8963564857:AAH3rLETsdnUCqRlHaU8DikNY2Tsfqrkfkg"


# 3. Функция, которая обрабатывает команду /start
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я O-clock-bot. Чтобы узнать точное время, напиши /oclock.\n\n"
        "Hi! I am O-clock-bot. To get the exact time, write /oclock."
    )

# 4. Функция, которая обрабатывает команду /oclock (основная функция)
async def oclock_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Указываем часовой пояс (Киев)
    kyiv_tz = pytz.timezone('Europe/Kiev')
    
    # Получаем текущее время в этом поясе
    now = datetime.datetime.now(kyiv_tz)
    
    # Форматируем время в удобный вид (Часы:Минуты)
    time_str = now.strftime("%H:%M")
    date_str = now.strftime("%d.%m.%Y") # Добавим еще дату для красоты

    # Отправляем сообщение
    response_text = f"🕒 Точное время / Exact time (Kyiv): **{time_str}**\n📅 Дата / Date: {date_str}"
    
    await update.message.reply_text(response_text, parse_mode='Markdown')


# 5. Основная функция запуска бота
if __name__ == '__main__':
    # Проверяем, есть ли токен
    if TOKEN == "ВАШ_ТОКЕН_ОТ_БОТФАТЕРА_СЮДА":
        print("❌ ОШИБКА: Пожалуйста, вставьте свой BOT_TOKEN в файл main.py!")
    else:
        print("Бот запускается...")
        
        # Создаем application
        application = ApplicationBuilder().token(TOKEN).build()

        # Добавляем обработчики команд
        start_handler = CommandHandler('start', start_command)
        oclock_handler = CommandHandler('oclock', oclock_command)

        application.add_handler(start_handler)
        application.add_handler(oclock_handler)

        # Запускаем бота
        print("Бот работает!")
        application.run_polling()
