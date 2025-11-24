from aiogram import Bot, Dispatcher 
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup 
from aiogram.filters import Command, CommandStart 
import asyncio 
import os
import json
from dotenv import load_dotenv 
load_dotenv()
token = os.environ.get("TOKEN")

bot = Bot(token=token)
dispatcher = Dispatcher()


with open(file="tasks.json", mode="w") as file:
    file.write(json.dumps({}, indent=4, ensure_ascii=False))

with open(file="tasks.json", mode="r") as file:
    user_data: list = json.load(file)

def save_data():
    with open(file="tasks.json", mode="w") as file:
        json.dump(user_data, file, indent=4, ensure_ascii=False)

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
    await message.answer(text=f"привет, {message.from_user.first_name} !", reply_markup= button())

user_waiting_task = {}

@dispatcher.message()
async def bot_message(message: Message):
    user_id = str(message.from_user.id)
    text = message.text
    if text == "создать задачу":
        user_waiting_task[user_id] = True
        await message.answer(text= "какую задачу ты хочешь добавить?")
        return

    if user_waiting_task.get(user_id):
        task = text
        user_data.setdefault(user_id, [])
        user_data[user_id].append(task)
        save_data()

        user_waiting_task[user_id] = False
        await message.answer(f"Задача добавлена ✅\nМожешь добавить ещё или выбрать действие", reply_markup=button())
        return

    if text == "посмотреть все задачи":
        tasks = user_data.get(user_id, [])
        if not tasks:
            await message.answer("У тебя пока нет задач 🙂")
        else:
            tasks_text = "\n".join([f"{i+1}. {t}" for i, t in enumerate(tasks)])
            await message.answer(f"Твои задачи:\n{tasks_text}")
        return

    if text == "очистить список":
        user_data[user_id] = []
        save_data()
        await message.answer("Список задач очищен 🗑️")
        return

        
async def main():
    await dispatcher.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())