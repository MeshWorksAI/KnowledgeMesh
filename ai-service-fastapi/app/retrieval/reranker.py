from sentence_transformers import CrossEncoder

reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

def rerank_results(question: str, results: list, top_k: int = 3):
    if not results:
        return []
    
    pairs = [
        (question, result["text"])
        for result in results
    ]

    scores = reranker.predict(pairs)

    for result, score in zip(results, scores):
        result["rerank_score"] = float(score)

    reranked_results = sorted (
        results, 
        key=lambda result: result["rerank_score"], 
        reverse=True
    )

    return reranked_results[:top_k]