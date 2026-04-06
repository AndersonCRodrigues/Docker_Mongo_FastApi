from bson import ObjectId

from app.database import database
from app.models.book_model import COLLECTION_NAME, book_helper
from app.schemas.book_schema import BookCreate, BookUpdate

collection = database[COLLECTION_NAME]


async def create_book(data: BookCreate) -> dict:
    result = await collection.insert_one(data.model_dump())
    new_book = await collection.find_one({"_id": result.inserted_id})
    return book_helper(new_book)


async def get_all_books() -> list[dict]:
    return [book_helper(book) async for book in collection.find()]


async def get_book_by_id(book_id: str) -> dict | None:
    if not ObjectId.is_valid(book_id):
        return None
    book = await collection.find_one({"_id": ObjectId(book_id)})
    return book_helper(book) if book else None


async def update_book(book_id: str, data: BookUpdate) -> dict | None:
    if not ObjectId.is_valid(book_id):
        return None
    update_data = data.model_dump(exclude_none=True)
    if not update_data:
        return await get_book_by_id(book_id)
    await collection.update_one({"_id": ObjectId(book_id)}, {"$set": update_data})
    return await get_book_by_id(book_id)


async def delete_book(book_id: str) -> bool:
    if not ObjectId.is_valid(book_id):
        return False
    result = await collection.delete_one({"_id": ObjectId(book_id)})
    return result.deleted_count > 0
