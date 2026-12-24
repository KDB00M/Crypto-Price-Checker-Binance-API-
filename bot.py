from crypto import BinanceClient
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import asyncio
import os
from dotenv import load_dotenv
load_dotenv("configuration.env")
bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
client = BinanceClient()
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привіт,я бот.Напииши назву монети по типу:BTC,ETH ")
@dp.message()
async def cmd_message(message: types.Message):
    await message.answer(client.send_request(message.text))
async def main():
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())