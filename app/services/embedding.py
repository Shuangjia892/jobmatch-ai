import math
import re
from collections import Counter
from functools import lru_cache
from typing import Sequence

from app.core.config import get_settings


@lru_cache(maxsize=1)
def _load_sentence_transformer():
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        return None
    return SentenceTransformer(get_settings().embedding_model)


def similarity_scores(query: str, documents: Sequence[str]) -> list[float]:
    model = _load_sentence_transformer()
    if model is not None:
        query_vector = model.encode([query], normalize_embeddings=True)
        doc_vectors = model.encode(list(documents), normalize_embeddings=True)
        return [float(score * 100) for score in (doc_vectors @ query_vector.T).reshape(-1)]

    return [_token_cosine(query, document) * 100 for document in documents]


def _token_cosine(left: str, right: str) -> float:
    left_counts = Counter(_tokens(left))
    right_counts = Counter(_tokens(right))
    if not left_counts or not right_counts:
        return 0.0

    common = set(left_counts) & set(right_counts)
    numerator = sum(left_counts[token] * right_counts[token] for token in common)
    left_norm = math.sqrt(sum(value * value for value in left_counts.values()))
    right_norm = math.sqrt(sum(value * value for value in right_counts.values()))
    return numerator / (left_norm * right_norm)


def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z][a-zA-Z0-9+#.]{1,}", text.lower())
