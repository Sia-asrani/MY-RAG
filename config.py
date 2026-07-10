# Embeddings
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

# Reranker
RERANKER_MODEL = "BAAI/bge-reranker-v2-m3"

# Vector DB
COLLECTION_NAME = "muj_handbook"

# Retrieval
RETRIEVAL_TOP_K = 20
RERANK_TOP_K = 5
CONTEXT_TOP_K = 3

# LLM
LLM_PROVIDER = "Groq"
LLM_MODEL = "llama-3.3-70b-versatile"
TEMPERATURE = 0

# Confidence
BEST_SCORE_THRESHOLD = -5
MIN_SCORE_GAP = 1