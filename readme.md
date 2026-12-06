# 📘 PDFMind AI
 
**An Intelligent Multi-Document Understanding, Question Answering and Personalized Learning Platform**
 
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-AI-4285F4?logo=google&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20DB-FF6F61)
![License](https://img.shields.io/badge/Use-Academic%20Project-6366f1)
 
PDFMind AI is a website where you upload one or more PDF files and talk to them in plain English. It finds the right pages, answers your question, and shows **page citations** so every answer can be verified. It can also turn a document into a **summary, a quiz and flashcards**. No sign-up or login is needed.
 
---
 
## 🎯 Problem Statement
 
Students and professionals spend hours reading long PDFs such as textbooks, manuals and research papers. Normal PDF readers only offer keyword search. They give no understanding, no summary and no way to test your knowledge.
 
## 💡 Solution
 
PDFMind AI uses **Retrieval-Augmented Generation (RAG)**. The document is split into chunks and stored as embeddings. When you ask a question, only the most relevant chunks are sent to Gemini, so answers come from your document and not from guesswork.
 
---
 
## ✨ Features
 
| Feature | Description |
|---|---|
| 🔓 No login | Open the website and start immediately |
| 📄 Multi-PDF upload | Up to 5 PDFs per user, 20 MB each |
| 💬 Chat with documents | Ask about one PDF or several together |
| 📌 Page citations | Every answer shows the file name and page number |
| 📝 Summary | Short overview with key points |
| 🧠 Quiz | Multiple-choice questions with scoring and score history |
| 🃏 Flashcards | Click-to-flip revision cards |
| 🔒 Private sessions | Each browser gets its own private document space |
 
---
 
## 🏗️ Architecture
 
```
 Browser (HTML / CSS / JS)
          │  REST API (JSON)
          ▼
 FastAPI Backend ──► PyMuPDF (extract text by page)
          │
          ├──► Gemini Embeddings ──► ChromaDB (vector store, one collection per session)
          │
          └──► Gemini LLM (answers, summary, quiz, flashcards)
```
 
### Working Flow
 
```
Upload PDF → Extract text → Split into chunks → Create embeddings → Store in ChromaDB
→ Ask a question → Retrieve relevant chunks → Gemini answers with page citations
```
 
---
 
## 🛠️ Tech Stack
 
| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, FastAPI, Uvicorn |
| AI / LLM | Google Gemini API |
| Embeddings | Gemini Embedding model |
| Vector database | ChromaDB |
| PDF processing | PyMuPDF |
| Browser storage | localStorage (chat history and quiz scores) |
 
---
 
## 📁 Project Structure
 
```
pdfmind-ai/
├── backend/
│   ├── main.py          # FastAPI app and API routes
│   ├── pdf_utils.py     # PDF text extraction and chunking
│   ├── rag.py           # Embeddings, vector store, retrieval
│   ├── llm.py           # Gemini calls: answer, summary, quiz, flashcards
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
└── README.md
```
 
---
 
## 🔌 API Endpoints
 
| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/upload` | Upload and process a PDF |
| GET | `/api/documents` | List uploaded documents |
| DELETE | `/api/documents/{doc_id}` | Delete a document |
| POST | `/api/chat` | Ask a question, returns answer and sources |
| POST | `/api/summary` | Generate summary and key points |
| POST | `/api/quiz` | Generate quiz questions |
| POST | `/api/flashcards` | Generate flashcards |
 
Interactive API docs are available at `http://127.0.0.1:8000/docs` when the server is running.
 
---
 
## 🗄️ Data Storage

PDFMind AI uses two databases:

**Supabase (PostgreSQL)** stores the application data:

| Table | Columns |
|---|---|
| `documents` | id, session_id, doc_id, filename, chunks, created_at |
| `chat_history` | id, session_id, question, answer, sources, created_at |
| `quiz_scores` | id, session_id, score, total, created_at |

**ChromaDB** stores the vector embeddings of every PDF chunk (id, text, embedding, doc_id, filename, page) for semantic search.
 
## 🚀 Getting Started
 
### Prerequisites
- Python 3.10 or higher
- A free Gemini API key from [Google AI Studio](https://aistudio.google.com)
 
### Installation
 
```bash
# 1. Clone the repository
git clone https://github.com/nishanth-1830/PDFMind-AI.git
cd PDFMind-AI/backend
 
# 2. Create and activate a virtual environment (Windows)
python -m venv venv
venv\Scripts\activate
 
# 3. Install dependencies
pip install -r requirements.txt
```
 
### Configure the API key
 
Create a file named `.env` inside the `backend` folder:
 
```
GEMINI_API_KEY=your_api_key_here
```
 
> Never commit the `.env` file. It is already listed in `.gitignore`.
 
### Run
 
```bash
uvicorn main:app
```
 
Open **http://127.0.0.1:8000** in your browser.
 
---
 
## 📖 How to Use
 
1. Click **Upload PDF** and choose one or more text-based PDFs.
2. Tick the documents you want to use (none ticked means all are used).
3. **Chat:** ask a specific question and check the page sources below the answer.
4. **Summary:** generate an overview and key points.
5. **Quiz:** answer the questions and see your score in Quiz History.
6. **Flashcards:** click a card to flip it.
 
> Scanned PDFs (photos of pages) are not supported because they contain no selectable text.
 
---
 
## ⚠️ Limitations
 
- Works only with text-based PDFs.
- The free Gemini API has daily request limits.
- Answers depend on the quality of the retrieved text, so specific questions work best.
 
## 🔮 Future Improvements
 
- OCR support for scanned PDFs
- User accounts with saved libraries
- Support for DOCX and PPTX files
- Deployment with a live public link
 
---
 
## 👨‍💻 Author
 
**K. Nishanth Reddy**
GitHub: [nishanth-1830](https://github.com/nishanth-1830)
 