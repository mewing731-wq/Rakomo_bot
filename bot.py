from aiogram import Bot, Dispatcher, executor, types
import aiohttp
import os

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add("🐶 Баксик", "🎲 Кубик")

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    await message.answer(
        "Привет! Выбери команду 👇",
        reply_markup=keyboard
    )

@dp.message_handler(lambda message: message.text == "🐶 Баксик")
async def send_dog(message: types.Message):
    api_url = "https://dog.ceo/api/breed/labrador/chocolate/images/random"

    async with aiohttp.ClientSession() as session:
        async with session.get(api_url) as response:
            data = await response.json()
            image_url = data["message"]

    await message.answer_photo(
        photo=image_url,
        caption="Это Баксик 🐕🤎"
    )

@dp.message_handler(lambda message: message.text == "🎲 Кубик")
async def dice(message: types.Message):
    await message.answer_dice(emoji="🎲")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
