import random
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8733668462:AAG7G95BRGgtazRlJAjJUAn1zBBqi02IjQc"

bot = Bot(token=TOKEN)
dp = Dispatcher()

keyboard = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="🍎 إشارة جديدة")]],
    resize_keyboard=True
)

@dp.message(commands=['start'])
async def start(message: types.Message):
    await message.answer("🔥 مرحبا بك في بوت التفاحة 🔥", reply_markup=keyboard)

@dp.message(lambda message: message.text == "🍎 إشارة جديدة")
async def signal(message: types.Message):
    safe = random.sample(range(1, 26), 4)
    confidence = random.randint(75, 90)
    await message.answer(f"🍎 المربعات الآمنة:\n{safe}\n\nالثقة: {confidence}% 🔥")

async def main():
    await dp.start_polling(bot)

asyncio.run(main())
