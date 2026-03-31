from llm import generate_text


def create_outline(title: str):
    prompt = f"""
    You are a professional book writer.

    Create a structured book outline for: "{title}"

    Requirements:
    - 5 to 7 chapters
    - Return only chapter titles in JSON list format
    """

    return generate_text(prompt)


def write_chapter(title: str, chapter_title: str):
    prompt = f"""
    You are a professional author.

    Book Title: {title}
    Chapter Title: {chapter_title}

    Write a detailed, well-structured chapter with headings and explanation.
    """

    return generate_text(prompt)