from crypto import BinanceClient
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
import asyncio
import os
from dotenv import load_dotenv

load_dotenv("configuration.env")
bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
client = BinanceClient()
sol = KeyboardButton(text="SOL")
eth = KeyboardButton(text="ETH")
btc = KeyboardButton(text="BTC")
bnb = KeyboardButton(text="BNB")
doge = KeyboardButton(text="DOGE")
kb = ReplyKeyboardMarkup(keyboard=[
    [btc, eth],
    [sol, bnb],
    [doge],
],
    resize_keyboard=True, input_field_placeholder="Введіть монету"
)


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Виберіть монету", reply_markup=kb)


@dp.message()
async def cmd_message(message: types.Message):
    await message.answer(client.send_request(message.text))


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
