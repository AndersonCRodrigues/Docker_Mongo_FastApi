from fastapi import APIRouter, HTTPException, status

from app.schemas.book_schema import BookCreate, BookResponse, BookUpdate
from app.services import book_service

router = APIRouter(prefix="/books", tags=["Livros"])


@router.post("/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
async def criar_livro(book: BookCreate):
    return await book_service.create_book(book)


@router.get("/", response_model=list[BookResponse])
async def listar_livros():
    return await book_service.get_all_books()


@router.get("/{book_id}", response_model=BookResponse)
async def buscar_livro(book_id: str):
    book = await book_service.get_book_by_id(book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Livro não encontrado")
    return book


@router.put("/{book_id}", response_model=BookResponse)
async def atualizar_livro(book_id: str, book: BookUpdate):
    updated = await book_service.update_book(book_id, book)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Livro não encontrado")
    return updated


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_livro(book_id: str):
    deleted = await book_service.delete_book(book_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Livro não encontrado")
