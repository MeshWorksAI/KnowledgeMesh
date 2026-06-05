# KnowledgeMesh AI

KnowledgeMesh AI is a production-oriented Retrieval-Augmented Generation (RAG) system that enables users to upload documents and ask natural language questions with grounded answers and source citations.

The project demonstrates how modern AI applications combine document ingestion, embeddings, vector databases, retrieval optimization, reranking, and LLM orchestration to deliver accurate and explainable responses.

# Architecture
![alt text](KnowledgeMesh_AI_Architecture.PNG)

# Current Features

### Document Ingestion

- ⁠Load multiple documents from a folder
- ⁠Automatic document chunking
- ⁠Chunk metadata tracking
- ⁠Source attribution support

### Embedding Generation

- ⁠Sentence Transformer embeddings
- ⁠Semantic representation of document chunks
- Vector generation for retrieval

### Vector Search

- ⁠Qdrant vector database
- Cosine similarity search
- ⁠Configurable Top-K retrieval

### Retrieval Guardrails

- ⁠Score threshold filtering
- ⁠Prevents low-confidence retrievals
- ⁠Returns a fallback response when context is insufficient

### Cross Encoder Reranking

- ⁠Initial retrieval from Qdrant
- ⁠Cross-encoder evaluates relevance between:
    * User question
    * Retrieved chunk
- ⁠Improves retrieval precision before answer generation

### LLM Answer Generation

- ⁠OpenAI-powered response generation
- ⁠Context-aware answer synthesis
- ⁠Grounded responses using retrieved documents

### Source Citations
Every answer includes:
- ⁠Source file name
- File path
- ⁠Chunk index
- ⁠Vector similarity score
- ⁠Rerank score


# Technology Stack

| Layer | Technology | Purpose |
|---------|------------|---------|
| Backend API | Java Spring Boot | Core backend APIs and future orchestration layer |
| AI Service | Python FastAPI | AI orchestration, retrieval, and response generation |
| Embedding Model | Sentence Transformers (all-MiniLM-L6-v2) | Generate vector embeddings |
| Vector Database | Qdrant | Semantic search and vector storage |
| LLM | OpenAI GPT | Generate grounded responses |
| Metadata Store | PostgreSQL | Document metadata and filtering (Phase 2) |
| Cache | Redis | Response caching and session memory (Phase 2) |
| Reranking | Cross Encoder (ms-marco-MiniLM-L6-v2) | Improve retrieval accuracy |
| Containerization | Docker | Local development environment |
| Messaging | Kafka | Asynchronous ingestion pipeline (Phase 3) |
| Cloud | AWS | Production deployment (Phase 3) |


# Retrieval Pipeline
Step 1: Embed Question <br>
Convert the user’s question into a vector embedding.

Step 2: Semantic Retrieval <br>
Retrieve the Top-K most similar chunks from Qdrant.

Step 3: Retrieval Guardrails <br>
Filter chunks below a configurable similarity threshold.

Step 4: Cross Encoder Reranking <br>
Re-rank retrieved chunks using a transformer-based relevance model.

Step 5: Context Construction <br>
Build the final context from reranked chunks.

Step 6: Answer Generation <br>
Generate a grounded answer using the LLM.

Step 7: Source Attribution <br>
Return citations alongside the generated response.

# Example Response

```python
{
  "question": "Why did my payment fail?",
  "answer": "Your payment may have failed due to insufficient balance, incorrect card details, expired cards, or bank-side restrictions.",
  "sources": [
    {
      "file_name": "payment_failures.txt",
      "file_path": "sample_docs/payment_failures.txt",
      "chunk_index": 0,
      "vector_score": 0.5282,
      "rerank_score": 6.7198
    }
  ]
}
```

# Configuration

Environment variables:

```python
OPENAI_API_KEY=your_api_key
TOP_K=10
RERANK_TOP_K=3
SCORE_THRESHOLD=0.30
```
# API Endpoints

Health Check

> GET /

Ingest Documents

> POST /ingest

Search Documents

> POST /search

Ask Questions

> POST /ask

Debug Retrieval

> POST /debug-search

# Project Structure

```KnowledgeMesh_AI/
├── ai-service-fastapi/
│   ├── app/
│   │   ├── config/
│   │   │   └── settings.py
│   │   ├── embeddings/
│   │   │   └── embedder.py
│   │   ├── ingestion/
│   │   │   ├── document_loader.py
│   │   │   ├── chunker.py
│   │   │   └── pipeline.py
│   │   ├── retrieval/
│   │   │   ├── vector_search.py
│   │   │   ├── query_pipeline.py
│   │   │   └── reranker.py
│   │   ├── llm/
│   │   │   └── generator.py
│   │   └── main.py
│   ├── sample_docs/
│   ├── requirements.txt
│   └── .env
│
├── backend-springboot/
├── docs/
├── infra/
│   └── docker-compose.yml
│
└── README.md
```

# Roadmap

### Phase 1 ✅ Completed

- ⁠Multi-document ingestion
- ⁠Chunking pipeline
- ⁠Embedding generation
- ⁠Qdrant integration
- ⁠Semantic retrieval
- Source citations 
- ⁠Retrieval guardrails
- ⁠Cross Encoder reranking
- FastAPI APIs
- ⁠Environment-based configuration

### Phase 2 🚧 In Progress

- ⁠Metadata filtering
- ⁠PostgreSQL metadata store
- ⁠Redis caching
- ⁠Hybrid search (keyword + vector)
- ⁠Streamed LLM responses
- Frontend UI

### Phase 3 🎯 Planned

- ⁠Query rewriting
- Multi-step retrieval
- ⁠Agentic workflows
- ⁠AI security and guardrails
- ⁠Evaluation framework
- ⁠Observability and monitoring
- ⁠AWS deployment


# Learning Goals

This project is part of my journey from Senior Backend Engineer to Applied AI Engineer.

The focus is not only on building a working RAG application, but also on understanding the engineering tradeoffs involved in:

- ⁠Retrieval quality
- Latency optimization
- ⁠AI system design
- ⁠Production readiness
- ⁠AI security and governance
- Observability and evaluation
- ⁠Scalable AI architectures

The long-term goal is to evolve KnowledgeMesh AI into a production-grade, enterprise-ready AI platform.
