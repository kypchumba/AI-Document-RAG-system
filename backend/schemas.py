from typing import List, Optional

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str
    indexed_chunks: int
    indexed_documents: int


class UploadResponse(BaseModel):
    document_id: int
    filename: str
    chunks_indexed: int
    message: str


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=2)
    top_k: int = Field(default=4, ge=1, le=10)
    use_llm: bool = False


class QueryResult(BaseModel):
    chunk_id: int
    document_id: int
    filename: str
    text: str
    score: float


class QueryResponse(BaseModel):
    question: str
    normalized_question: str
    answer: Optional[str] = None
    results: List[QueryResult]
