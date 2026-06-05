from app.embeddings.embedder import generate_embeddings
from app.retrieval.vector_search import VectorStore
from app.llm.generator import generate_response
from app.retrieval.reranker import rerank_results
from app.config.settings import TOP_K, SCORE_THRESHOLD, RERANK_TOP_K
import re

def search_documents(question: str):
    query_embedding = generate_embeddings([question])[0]
    vector_store = VectorStore()
    results = vector_store.search(query_embedding, limit = TOP_K)

    return {
        "question": question,
        "matches": results
    }


def search_and_answer(question: str):
    query_embedding = generate_embeddings([question])[0]
    vector_store = VectorStore()

    #Step 1: Search for relevant chunks from Qdrant
    results = vector_store.search(query_embedding, limit = TOP_K)

    #Step 2: Filter results based on score threshold (Retrieval guardrail))
    results = [result for result in results if result["score"] >= SCORE_THRESHOLD]

    if not results:
        return {
            "question": question,
            "answer": "I don't know based on the provided context.",
            "sources": []   
        }
    
    #Step 3: Rerank results using a cross-encoder model
    results = rerank_results(question, results, top_k = RERANK_TOP_K)

    #Step 4: Build LLm context from reranked results and generate answer  
    context_chunks = [
        f"[{i+1}] {result['text']}" 
        for i, result in enumerate(results)
    ]

    answer = generate_response(question, context_chunks)

    sources = [
        {
            "source_id": i+1,
            "file_name": res.get("file_name"),
            "file_path": res.get("file_path"),
            "chunk_index": res.get("chunk_index"),
            "score": res.get("score"),
            "rerank_score": res.get("rerank_score"),
            "text": res.get("text", "")[:150] + "..."
        }
        for i, res in enumerate(results)
    ]

    used_sources_ids = set(
        int(source_id)
        for source_id in re.findall(r'\[(\d+)\]', answer)
    )

    filtered_sources = [
        source
        for source in sources
        if source["source_id"] in used_sources_ids
    ]

    if not filtered_sources:
        filtered_sources = sources

    if len(filtered_sources) > 2:
        print("Warning: More than 2 sources cited in the answer. Consider increasing the limit or improving source selection.")

    return {
        "question": question,
        "answer": answer,
        "sources": filtered_sources
    }