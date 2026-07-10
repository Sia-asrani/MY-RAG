from sentence_transformers import CrossEncoder

MODEL_NAME = "BAAI/bge-reranker-v2-m3"


class Reranker:
    def __init__(self, model_name=MODEL_NAME):
        self.model_name = model_name
        self._model = None

    def _get_model(self):
        if self._model is None:
            self._model = CrossEncoder(self.model_name)
        return self._model

    def predict(self, sentence_pairs):
        return self._get_model().predict(sentence_pairs)


reranker = Reranker()


def rerank(query, retrieved_chunks, top_k=5):
    """
    Parameters
    ----------
    query : str
    retrieved_chunks : List[ScoredPoint]
    Returns
    -------
    List[ScoredPoint]
        Same Qdrant objects sorted by reranker score.
    """
    sentence_pairs = [
        (query, chunk.payload["text"])
        for chunk in retrieved_chunks
    ]

    scores = reranker.predict(sentence_pairs)

    reranked = sorted(
        zip(retrieved_chunks, scores),
        key=lambda x: x[1],
        reverse=True,
    )

    return [chunk for chunk, _ in reranked[:top_k]]