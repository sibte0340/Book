from pydantic import BaseModel


class BookRequest(BaseModel):
    title: str