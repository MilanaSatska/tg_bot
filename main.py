from aiogram import Bot, Dispatcher 
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup 
from aiogram.filters import Command, CommandStart 
import asyncio 
import os
from dotenv import load_dotenv 
load_dotenv()
token = os.environ.get("TOKEN")
bot = Bot(token=token)
dispatcher = Dispatcher()