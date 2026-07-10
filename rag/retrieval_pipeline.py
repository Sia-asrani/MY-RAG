"""Only for small retreival tasks, not dense retreival"""

from embeddings.retrieval import retrieve
from embeddings.reranker import rerank


def retrieve_context(query, retrieval_k=20, rerank_k=5):
    retrieved = retrieve(query, top_k=retrieval_k)
    reranked = rerank( query, retrieved, top_k=rerank_k)
    return reranked
