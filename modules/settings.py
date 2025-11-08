import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher



PATH_TO_ENV = os.path.abspath(os.path.join(__file__, "..", "..", ".env"))
load_dotenv(PATH_TO_ENV)

TOKEN_BOT = os.getenv("TOKEN")
bot = Bot(token=TOKEN_BOT)
dp = Dispatcher()