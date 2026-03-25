# AI Document Knowledge Assistant

A full-stack Retrieval-Augmented Generation (RAG) demo that lets users upload documents, index semantic embeddings, and ask grounded questions through a Vue + FastAPI application.

## Stack

- Frontend: Vue 3, Vite, Tailwind CSS, Axios
- Backend: FastAPI, Uvicorn, SQLite
- Retrieval: Sentence Transformers, FAISS
- Optional generation: Flan-T5 Small via Hugging Face Transformers

## Project Structure

```text
backend/
  main.py
  routes.py
  schemas.py
  db/
  rag/
frontend/
  src/
README.md
```

## Backend Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

### API Endpoints

- `GET /health`: health check plus indexed document stats
- `POST /upload`: upload and index a PDF or TXT file
- `POST /query`: semantic retrieval with optional local LLM answer synthesis

Example query payload:

```json
{
  "question": "What are the key findings?",
  "top_k": 4,
  "use_llm": false
}
```

## Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The app will run at `http://127.0.0.1:5173`.

## How It Works

1. Upload a PDF or TXT document from the Vue UI.
2. FastAPI stores the file, extracts text, normalizes whitespace, and splits it into overlapping chunks.
3. The sentence-transformer model turns each chunk into an embedding.
4. FAISS stores vectors for top-k similarity search.
5. SQLite stores document and chunk metadata.
6. Queries are lightly spell-corrected, embedded, and searched against the FAISS index.
7. The backend returns the most relevant chunks, with optional Flan-T5 grounded answer synthesis.

## Notes

- The FAISS index is rebuilt from SQLite metadata on server startup.
- Query typo correction is intentionally lightweight and works best for minor misspellings.
- `use_llm=true` will download model weights on first run, so the first query can be slower.

## Next Improvements

- Persist FAISS index to disk for faster restarts
- Add multi-user authentication
- Stream generated answers
- Add document tags and filtering
- Dockerize backend and frontend
