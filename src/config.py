from os import getenv
from dotenv import load_dotenv; load_dotenv()

from aiogram import Bot
from aiogram.client.default import DefaultBotProperties



TOKEN = getenv('TOKEN')
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode='HTML'))


URL_TO_PARSE = 'https://habr.com/ru/articles' # URL, который будет парситься.

TIME_TO_PARSE = int(getenv('TIME_TO_PARSE'))
PAGES_TO_PARSE = int(getenv('PAGES_TO_PARSE'))