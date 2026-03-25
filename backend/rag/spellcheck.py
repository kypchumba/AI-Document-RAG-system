import re
from difflib import get_close_matches
from typing import Iterable


TOKEN_PATTERN = re.compile(r"\b\w+\b")


def correct_query(query: str, vocabulary: Iterable[str]) -> str:
    vocab = set(vocabulary)
    if not vocab:
        return query

    def replace(match: re.Match[str]) -> str:
        token = match.group(0)
        if len(token) <= 3 or token.lower() in vocab:
            return token
        suggestion = get_close_matches(token.lower(), vocab, n=1, cutoff=0.84)
        return suggestion[0] if suggestion else token

    return TOKEN_PATTERN.sub(replace, query.lower())
