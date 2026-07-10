from sentence_transformers import SentenceTransformer

#change to "all-MiniLM-L6-v2", if problem
model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5",
    device="cpu"
)


def embed_text(text):

    return model.encode(
        text,
        normalize_embeddings=True
    )
    
    
    