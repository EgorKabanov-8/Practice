from config import bot
from app.handlers import rt as rtHandlers
from app.callbacks import rt as rtCallbacks

from asyncio import run

from aiogram import Dispatcher


dp = Dispatcher()



async def main():
    dp.include_router(rtHandlers)
    dp.include_router(rtCallbacks)

    print("(V) main.py: Бот запущен.")
    
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        run(main())
    except Exception as e:
        print(f"(XX) main.py: Ошибка при запуске бота: {e}.")