import uuid
from app.db import load_db, save_db
from app.llm import ask_llm


# -------------------------
# CREATE BOOK
# -------------------------
def create_book(title, notes):
    db = load_db()

    book_id = str(uuid.uuid4())[:8]

    db[book_id] = {
        "title": title,
        "notes": notes,
        "outline": [],
        "chapters": [],
        "chapter_index": 0
    }

    save_db(db)
    return book_id


# -------------------------
# GENERATE OUTLINE
# -------------------------
def generate_outline(book_id):
    db = load_db()

    if book_id not in db:
        return {"error": "Book not found"}

    book = db[book_id]

    prompt = f"""
Create a structured chapter outline for a book.

Title: {book['title']}
Notes: {book['notes']}

Return only a JSON list of chapter titles.
"""

    outline_text = ask_llm(prompt)

    try:
        import json
        outline = json.loads(outline_text)
    except:
        outline = outline_text.split("\n")

    book["outline"] = outline
    book["chapter_index"] = 0

    db[book_id] = book
    save_db(db)

    return outline


# -------------------------
# NEXT CHAPTER
# -------------------------
def next_chapter(book_id):
    db = load_db()

    if book_id not in db:
        return {"error": "Book not found"}

    book = db[book_id]

    if book["chapter_index"] >= len(book["outline"]):
        return {"message": "All chapters completed"}

    chapter_title = book["outline"][book["chapter_index"]]

    context = "\n\n".join(book["chapters"][-2:])

    prompt = f"""
Write a detailed book chapter.

Title: {book['title']}
Chapter: {chapter_title}

Previous context:
{context}

Write in detailed, structured format.
"""

    chapter_content = ask_llm(prompt)

    chapter = {
        "title": chapter_title,
        "content": chapter_content
    }

    book["chapters"].append(chapter)
    book["chapter_index"] += 1

    db[book_id] = book
    save_db(db)

    return chapter


# -------------------------
# GET BOOK
# -------------------------
def get_book(book_id):
    db = load_db()

    if book_id not in db:
        return {"error": "Book not found"}

    return db[book_id]


# -------------------------
# COMPILE BOOK
# -------------------------
def compile_book(book_id):
    db = load_db()

    if book_id not in db:
        return {"error": "Book not found"}

    book = db[book_id]

    text = f"# {book['title']}\n\n"

    for ch in book["chapters"]:
        text += f"\n\n## {ch['title']}\n\n{ch['content']}\n"

    path = f"app/{book_id}_book.txt"

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    return {"file": path}