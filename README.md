# RAG-MUJ

A Retrieval-Augmented Generation (RAG) system for answering questions from the Manipal University Jaipur Academic Handbook.

The project implements an end-to-end retrieval pipeline consisting of hierarchy-aware PDF parsing, hybrid chunking, dense retrieval using BGE embeddings and Qdrant, cross-encoder reranking, confidence-based rejection, and LLM-powered answer generation using Groq-hosted GPT-OSS 20B.

---

## Features

- Hierarchy-aware PDF parsing
- Hybrid chunking
  - Hierarchy chunks
  - Semantic chunks
  - Table chunks
- BGE (`BAAI/bge-small-en-v1.5`) dense embeddings
- Qdrant vector database
- Cross-encoder reranking
- Confidence-based answer rejection
- Prompt construction with retrieved context
- LLM answer generation using Groq-hosted GPT-OSS 20B
- Retrieval evaluation using Recall@K and MRR

---

## Architecture

```
                    PDF Handbook
                         │
                         ▼
                 PDF Parser (PyMuPDF)
                         │
                         ▼
                Hybrid Chunking Pipeline
      ┌─────────────┬─────────────┬─────────────┐
      │Hierarchy    │Semantic     │Table        │
      └─────────────┴─────────────┴─────────────┘
                         │
                         ▼
                BGE Dense Embeddings
                         │
                         ▼
                    Qdrant Vector DB
                         │
                         ▼
                  Dense Retriever
                         │
                         ▼
              Cross Encoder Reranker
                         │
                         ▼
               Confidence Estimation
                         │
                         ▼
                 Context Construction
                         │
                         ▼
                  Prompt Construction
                         │
                         ▼
         Groq (OpenAI GPT-OSS 20B)
                         │
                         ▼
                      Final Answer
```

---

## Project Structure

```
RAG-MUJ/

├── data/               # Source PDF
├── embeddings/         # Embedding generation and retrieval
├── eval/               # Retrieval evaluation
├── output/             # Parsed chunks
├── parser/             # Parsing and chunking pipeline
├── qdrant_db/          # Local Qdrant database
├── rag/                # End-to-end RAG pipeline
├── reranking/          # Cross-encoder reranker
├── vector_db/          # Qdrant utilities

├── config.py
├── main.py
├── requirements.txt
├── README.md
└── .env.EXAMPLE
```

---

## Retrieval Pipeline

1. Parse handbook PDF
2. Generate hierarchy-aware chunks
3. Generate BGE embeddings
4. Store embeddings in Qdrant
5. Retrieve Top-K documents
6. Rerank using Cross Encoder
7. Reject low-confidence results
8. Build context
9. Construct prompt
10. Generate answer using Groq

---

## Evaluation

The project includes a retrieval evaluation framework using manually labelled questions.

Metrics:

- Recall@1
- Recall@3
- Recall@5
- Mean Reciprocal Rank (MRR)

Example results:

```
Recall@1 : 66.67%
Recall@3 : 100.00%
Recall@5 : 100.00%
MRR       : 0.7778
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
cd RAG-MUJ
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Copy `.env.EXAMPLE` to `.env` and replace the placeholder with your Groq API key. Create a key at [console.groq.com/keys](https://console.groq.com/keys). Keep `.env` private; it is ignored by Git.

Windows PowerShell:

```powershell
Copy-Item .env.EXAMPLE .env
```

Linux / macOS:

```bash
cp .env.EXAMPLE .env
```

```
GROQ_API_KEY=your_groq_api_key_here
```

---

## Building the Vector Database

Generate chunks

```bash
python main.py
```

Generate embeddings and populate Qdrant

```bash
python -m embeddings.generate_qdrant
```

---

## Running the RAG Pipeline

```bash
python -m rag.rag_pipeline
```

Example

```
Ask a question:

What attendance is required?
```

---

## Technologies Used

- Python
- PyMuPDF
- Sentence Transformers
- BAAI/bge-small-en-v1.5
- BAAI/bge-reranker-v2-m3
- Qdrant
- Groq API
- OpenAI GPT-OSS 20B (served by Groq)

---

## Design Decisions

- **Hierarchy-aware chunking** preserves document structure and reduces context fragmentation.
- **BGE embeddings** were chosen for strong semantic retrieval performance with a lightweight model suitable for CPU inference.
- **Qdrant** provides efficient local vector search with metadata support.
- **Cross-encoder reranking** improves ranking quality after dense retrieval.
- **Confidence-based rejection** prevents the LLM from generating answers when the retrieved context is insufficient.
- **Modular pipeline design** separates parsing, retrieval, reranking, prompt construction, and generation for easier maintenance and testing.

---

## Future Improvements

- Hybrid dense + sparse retrieval
- Metadata-aware filtering
- Streaming responses
- Batch embedding generation
- RAGAS / DeepEval based answer evaluation

---

## License

This project is intended for educational and research purposes.
