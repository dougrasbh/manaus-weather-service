import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from bson.codec_options import DatetimeConversion

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")

client = AsyncIOMotorClient(
    DATABASE_URL,
    datetime_conversion=DatetimeConversion.DATETIME_AUTO
)

db = client[DATABASE_NAME]

async def get_db():
    return db
