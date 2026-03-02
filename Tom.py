import os
import asyncio
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import Command

import greetings_module

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
USER_ID = os.getenv("USER_ID")

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

async def get_greetings():
    if USER_ID:
        try:
            random_phrase = greetings_module.get_random_quote()
            await bot.send_message(chat_id=int(USER_ID), text=random_phrase)
            print(f"Сообщение отправлено пользователю {USER_ID}")
        except Exception as e:
            print(f"Ошибка при отправке: {e}")
    else:
        print("Ошибка: USER_ID не найден в .env!")

async def main():
    dp.startup.register(get_greetings)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())