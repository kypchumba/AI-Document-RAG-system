from dataclasses import dataclass


@dataclass
class DocumentRecord:
    id: int
    filename: str
    path: str


@dataclass
class ChunkRecord:
    id: int
    document_id: int
    chunk_index: int
    text: str
