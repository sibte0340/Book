from fastapi import FastAPI
from pydantic import BaseModel

from app.engine import (
    create_book,
    generate_outline,
    next_chapter,
    get_book,
    compile_book
)

app = FastAPI()


# -------------------------
# MODELS
# -------------------------
class BookInput(BaseModel):
    title: str
    notes: str


# -------------------------
# CREATE BOOK
# -------------------------
@app.post("/create-book")
def create(data: BookInput):
    return {"book_id": create_book(data.title, data.notes)}


# -------------------------
# OUTLINE
# -------------------------
@app.post("/generate-outline/{book_id}")
def outline(book_id: str):
    return generate_outline(book_id)


# -------------------------
# NEXT CHAPTER
# -------------------------
@app.post("/next-chapter/{book_id}")
def chapter(book_id: str):
    return next_chapter(book_id)


# -------------------------
# GET BOOK
# -------------------------
@app.get("/book/{book_id}")
def book(book_id: str):
    return get_book(book_id)


# -------------------------
# COMPILE
# -------------------------
@app.post("/compile/{book_id}")
def compile(book_id: str):
    return compile_book(book_id)