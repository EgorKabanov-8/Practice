from config import TOKEN
from app.handlers import rt as rtHandlers
from app.callbacks import rt as rtCallbacks

from asyncio import run

from aiogram import Bot, Dispatcher


bot = Bot(token=TOKEN)
dp = Dispatcher()



async def main():
    dp.include_router(rtHandlers)
    dp.include_router(rtCallbacks)
    
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        run(main())
        print("(V) main.py: Бот запущен.")
    except Exception as e:
        print(f"(XX) main.py: Ошибка при запуске бота: {e}.")