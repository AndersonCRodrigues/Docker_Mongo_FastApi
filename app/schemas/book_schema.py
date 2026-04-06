from pydantic import BaseModel, Field


class BookCreate(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=200, examples=["Dom Casmurro"])
    autor: str = Field(..., min_length=1, max_length=100, examples=["Machado de Assis"])
    ano_publicacao: int = Field(..., ge=0, le=2100, examples=[1899])
    genero: str = Field(..., min_length=1, max_length=50, examples=["Romance"])


class BookUpdate(BaseModel):
    titulo: str | None = Field(None, min_length=1, max_length=200)
    autor: str | None = Field(None, min_length=1, max_length=100)
    ano_publicacao: int | None = Field(None, ge=0, le=2100)
    genero: str | None = Field(None, min_length=1, max_length=50)


class BookResponse(BookCreate):
    id: str
