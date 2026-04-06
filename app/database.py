import os

from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URL = os.getenv("MONGO_URL", "mongodb://mongodb:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "biblioteca")

client = AsyncIOMotorClient(MONGO_URL)
database = client[DATABASE_NAME]
