from typing import List, Sequence

import faiss
import numpy as np


class FaissRetriever:
    def __init__(self, dimension: int = 384) -> None:
        self.dimension = dimension
        self.index = faiss.IndexFlatIP(dimension)
        self.chunk_ids: List[int] = []

    def add(self, embeddings: np.ndarray, chunk_ids: Sequence[int]) -> None:
        if len(embeddings) == 0:
            return
        self.index.add(embeddings)
        self.chunk_ids.extend(chunk_ids)

    def search(self, query_embedding: np.ndarray, top_k: int) -> List[tuple[int, float]]:
        if self.index.ntotal == 0:
            return []
        scores, indices = self.index.search(query_embedding, top_k)
        results: List[tuple[int, float]] = []
        for idx, score in zip(indices[0], scores[0]):
            if idx == -1:
                continue
            results.append((self.chunk_ids[idx], float(score)))
        return results

    @property
    def size(self) -> int:
        return self.index.ntotal
