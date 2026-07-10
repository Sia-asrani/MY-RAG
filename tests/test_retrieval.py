from rag.retrieval_pipeline import retrieve_context

results = retrieve_context(
    "What attendance is required?"
)

for r in results:

    print(r.payload["section"])
    print(r.payload["text"][:300])
    print("=" * 80)