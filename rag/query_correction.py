import difflib
import json
import re
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def _handbook_vocabulary():
    vocabulary = {
        "attendance",
        "criteria",
        "examination",
        "requirement",
        "student",
    }
    chunks_path = Path(__file__).resolve().parent.parent / "output" / "chunks.json"

    if not chunks_path.exists():
        return vocabulary

    with chunks_path.open(encoding="utf-8") as chunks_file:
        chunks = json.load(chunks_file)

    for chunk in chunks:
        for field in ("text", "section", "subsection", "major_section"):
            value = chunk.get(field)
            if isinstance(value, str):
                vocabulary.update(word.lower() for word in re.findall(r"[A-Za-z]{5,}", value))

    return vocabulary


def correct_query(query):
    vocabulary = _handbook_vocabulary()

    def correct_word(match):
        word = match.group(0)
        normalized = word.lower()

        if len(word) < 5 or normalized in vocabulary:
            return word

        candidates = difflib.get_close_matches(
            normalized,
            vocabulary,
            n=1,
            cutoff=0.86,
        )
        if not candidates or abs(len(candidates[0]) - len(normalized)) > 1:
            return word

        replacement = candidates[0]
        if word.isupper():
            return replacement.upper()
        if word.istitle():
            return replacement.title()
        return replacement

    return re.sub(r"[A-Za-z]+", correct_word, query)
