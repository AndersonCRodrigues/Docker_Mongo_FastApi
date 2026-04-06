COLLECTION_NAME = "books"


def book_helper(book: dict) -> dict:
    return {
        "id": str(book["_id"]),
        "titulo": book["titulo"],
        "autor": book["autor"],
        "ano_publicacao": book["ano_publicacao"],
        "genero": book["genero"],
    }
