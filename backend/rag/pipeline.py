from pathlib import Path
import re
from typing import Dict, List
from uuid import uuid4

from fastapi import UploadFile

from backend.db.database import get_connection, initialize_database
from backend.rag.chunker import chunk_text
from backend.rag.document_loader import SUPPORTED_EXTENSIONS, load_document_text
from backend.rag.embeddings import embed_texts
from backend.rag.retriever import FaissRetriever
from backend.rag.spellcheck import correct_query
from backend.schemas import QueryRequest, QueryResponse, QueryResult, UploadResponse


class RAGPipeline:
    def __init__(self, upload_dir: Path) -> None:
        self.upload_dir = upload_dir
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        initialize_database()
        self.retriever = FaissRetriever()
        self.chunk_lookup: Dict[int, dict] = {}
        self.vocabulary: set[str] = set()
        self._bootstrap_from_database()

    async def ingest(self, file: UploadFile) -> UploadResponse:
        suffix = Path(file.filename or "").suffix.lower()
        if suffix not in SUPPORTED_EXTENSIONS:
            allowed = ", ".join(sorted(SUPPORTED_EXTENSIONS))
            raise ValueError(f"Only {allowed} files are supported.")

        content = await file.read()
        if not content:
            raise ValueError("The uploaded file is empty.")

        target = self.upload_dir / f"{uuid4().hex}_{Path(file.filename).name}"
        target.write_bytes(content)

        text = load_document_text(target)
        chunks = chunk_text(text)
        if not chunks:
            raise ValueError("No extractable text was found in the uploaded document.")

        document_id = self._insert_document(filename=file.filename, path=str(target))
        chunk_ids = self._insert_chunks(document_id=document_id, chunks=chunks)
        embeddings = embed_texts(chunks)
        self.retriever.add(embeddings, chunk_ids)

        for chunk_id, chunk_text_value in zip(chunk_ids, chunks):
            self.chunk_lookup[chunk_id] = {
                "document_id": document_id,
                "filename": file.filename,
                "text": chunk_text_value,
            }
            self.vocabulary.update(re.findall(r"\b[a-zA-Z]{4,}\b", chunk_text_value.lower()))

        return UploadResponse(
            document_id=document_id,
            filename=file.filename,
            chunks_indexed=len(chunks),
            message="Document uploaded and indexed successfully.",
        )

    def query(self, payload: QueryRequest) -> QueryResponse:
        if self.retriever.size == 0:
            raise ValueError("No documents have been indexed yet.")

        normalized_question = correct_query(payload.question, self.vocabulary)
        query_embedding = embed_texts([normalized_question])
        matches = self.retriever.search(query_embedding, payload.top_k)

        results: List[QueryResult] = []
        for chunk_id, score in matches:
            chunk = self.chunk_lookup[chunk_id]
            results.append(
                QueryResult(
                    chunk_id=chunk_id,
                    document_id=chunk["document_id"],
                    filename=chunk["filename"],
                    text=chunk["text"],
                    score=round(score, 4),
                )
            )

        answer = None
        if payload.use_llm and results:
            from backend.rag.llm import generate_grounded_answer

            context = "\n\n".join(result.text for result in results)
            answer = generate_grounded_answer(normalized_question, context)

        return QueryResponse(
            question=payload.question,
            normalized_question=normalized_question,
            answer=answer,
            results=results,
        )

    def _bootstrap_from_database(self) -> None:
        with get_connection() as connection:
            rows = connection.execute(
                """
                SELECT chunks.id, chunks.document_id, chunks.text, documents.filename
                FROM chunks
                JOIN documents ON documents.id = chunks.document_id
                ORDER BY chunks.id ASC
                """
            ).fetchall()

        if not rows:
            return

        texts = [row["text"] for row in rows]
        chunk_ids = [row["id"] for row in rows]
        embeddings = embed_texts(texts)
        self.retriever.add(embeddings, chunk_ids)

        for row in rows:
            self.chunk_lookup[row["id"]] = {
                "document_id": row["document_id"],
                "filename": row["filename"],
                "text": row["text"],
            }
            self.vocabulary.update(re.findall(r"\b[a-zA-Z]{4,}\b", row["text"].lower()))

    def _insert_document(self, filename: str, path: str) -> int:
        with get_connection() as connection:
            cursor = connection.execute(
                "INSERT INTO documents (filename, path) VALUES (?, ?)",
                (filename, path),
            )
            connection.commit()
            return int(cursor.lastrowid)

    def _insert_chunks(self, document_id: int, chunks: List[str]) -> List[int]:
        chunk_ids: List[int] = []
        with get_connection() as connection:
            cursor = connection.cursor()
            for index, chunk in enumerate(chunks):
                cursor.execute(
                    "INSERT INTO chunks (document_id, chunk_index, text) VALUES (?, ?, ?)",
                    (document_id, index, chunk),
                )
                chunk_ids.append(int(cursor.lastrowid))
            connection.commit()
        return chunk_ids

    @property
    def index_size(self) -> int:
        return self.retriever.size

    @property
    def document_count(self) -> int:
        with get_connection() as connection:
            row = connection.execute("SELECT COUNT(*) AS count FROM documents").fetchone()
        return int(row["count"])
