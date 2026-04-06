from fastapi import FastAPI

from app.routes.book_routes import router as book_router

app = FastAPI(
    title="Biblioteca API",
    description="CRUD de Livros com FastAPI e MongoDB",
    version="1.0.0",
)

app.include_router(book_router)


@app.get("/")
async def root():
    return {"message": "Bem-vindo à API da Biblioteca!"}
