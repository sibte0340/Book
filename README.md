# 📚 Automated Book Generation System (AI + Ollama + FastAPI)

An AI-powered backend system that automatically generates books from a title. It creates structured outlines, writes chapters using LLMs (Ollama), stores progress, and compiles the final book into a file.

---

# 🚀 Features

* 📖 Create a book using title + notes
* 🧠 AI-generated chapter outlines (via Ollama)
* ✍️ Automatic chapter generation with memory
* 🔁 Step-by-step chapter creation system
* 💾 Persistent storage using JSON database
* 📊 Track book progress anytime
* 📦 Compile final book into `.txt` file
* ⚡ FastAPI + Swagger UI support

---

# 🏗️ Project Structure

```
book/
│
├── app/
│   ├── main.py          # FastAPI routes
│   ├── engine.py        # Core logic (book + chapters)
│   ├── db.py            # JSON database handler
│   ├── llm.py           # Ollama integration
│   └── db.json          # Data storage
│
└── requirements.txt
```

---

# ⚙️ Installation

## 1. Clone repository

```bash
git clone https://github.com/your-username/book-generator.git
cd book-generator
```

---

## 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Install & run Ollama

Make sure Ollama is installed and running:

```bash
ollama run llama3
```

Default API used:

```
http://localhost:11434
```

---

## 5. Run FastAPI server

```bash
uvicorn app.main:app --reload
```

---

# 📡 API Endpoints

## 🟢 Create Book

```http
POST /create-book
```

### Request:

```json
{
  "title": "AI in Healthcare",
  "notes": "Focus on real-world applications"
}
```

### Response:

```json
{
  "book_id": "abc12345"
}
```

---

## 🟡 Generate Outline

```http
POST /generate-outline/{book_id}
```

### Response:

```json
[
  "Introduction",
  "Machine Learning Basics",
  "AI in Diagnosis",
  "Future of AI"
]
```

---

## ✏️ Update Outline (Optional)

```http
PUT /update-outline/{book_id}
```

### Request:

```json
{
  "outline": [
    "Intro",
    "AI Basics",
    "Advanced AI"
  ]
}
```

---

## ✍️ Generate Next Chapter

```http
POST /next-chapter/{book_id}
```

Generates next chapter one by one using stored context.

---

## 📊 Get Book State

```http
GET /book/{book_id}
```

Returns:

* title
* outline
* chapters
* progress

---

## 📦 Compile Final Book

```http
POST /compile/{book_id}
```

Creates final book file:

```
app/{book_id}_book.txt
```

---

# 🧠 How It Works

```
User Input (Title)
        ↓
Create Book
        ↓
Generate Outline (AI)
        ↓
Optional Manual Edit
        ↓
Generate Chapters (Step-by-step)
        ↓
Store Progress (JSON DB)
        ↓
Compile Final Book
```

---

# 🤖 AI Model (Ollama)

This project uses Ollama for local LLM inference.

Default model:

```
llama3
```

You can change it in:

```
llm.py
```

---

# 💾 Storage System

* Lightweight JSON-based database
* Stored in:

```
app/db.json
```

Each book contains:

```json
{
  "title": "...",
  "notes": "...",
  "outline": [],
  "chapters": [],
  "chapter_index": 0
}
```

---

# ⚠️ Common Issues

### ❌ Book not found error

Make sure you're using the correct `book_id` returned from `/create-book`

---

### ❌ Empty outline or invalid JSON

Ensure Ollama is running and returning structured output.

---

### ❌ Server error (db issue)

Ensure `db.json` contains:

```json
{}
```

---

# 🔥 Future Improvements

* React frontend UI
* PostgreSQL / MongoDB integration
* PDF export
* Chapter editing UI
* Multi-user system
* Streaming chapter generation

---

# 👨‍💻 Author

Built as a modular AI book generation system using:

* FastAPI
* Ollama
* Python
* JSON storage

---
