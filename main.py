import asyncio
import logging
import sys
from os import getenv

from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message
from sqlalchemy import insert

from db.models import Base, engine, User, Session

TOKEN = "8496586370:AAHGR8xVG3QvKkDA3FkCxbFFaFOwTuvs2zQ"
dp = Dispatcher()


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    qry = insert(User).values(user_id=message.from_user.id , fullname=message.from_user.full_name)
    with Session() as session:
        session.execute(qry)
        session.commit()

    await message.answer(f"Hello, {html.bold(message.from_user.full_name)}!")

async def main() -> None:
    Base.metadata.create_all(engine)
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())