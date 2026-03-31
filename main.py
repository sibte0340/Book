from fastapi import FastAPI
from models import BookRequest
from workflow import create_outline, write_chapter

app = FastAPI()


@app.post("/generate-outline")
def generate_outline(req: BookRequest):
    outline = create_outline(req.title)
    return {"outline": outline}


@app.post("/generate-chapter")
def generate_chapter(req: dict):
    title = req["title"]
    chapter_title = req["chapter_title"]

    content = write_chapter(title, chapter_title)

    return {
        "chapter_title": chapter_title,
        "content": content
    }