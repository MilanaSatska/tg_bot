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

def button():
    button1 = KeyboardButton(text="создать задачу" )
    button2 = KeyboardButton (text="посмотреть все задачи")
    button3 = KeyboardButton(text="очистить список")
    list_buttons = [
        [button1], 
        [button2],
        [button3]
    ]
    markup = ReplyKeyboardMarkup(keyboard=list_buttons)
    return markup

@dispatcher.message(CommandStart())
async def bot_start(message: Message):
    await message.answer(text=f"привет {message.from_user.first_name} !", reply_markup= button())

async def main():
    await dispatcher.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())