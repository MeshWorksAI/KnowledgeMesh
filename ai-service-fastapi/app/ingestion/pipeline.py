from app.ingestion.loader import load_text_file
from app.ingestion.chunker import chunk_text
from app.embeddings.embedder import generate_embeddings
from app.retrieval.vector_search import VectorStore
from app.ingestion.document_loader import DocumentLoader

def run_pipeline(folder_path: str):
    document_loader = DocumentLoader()
    documents = document_loader.load_documents(folder_path)

    all_chunks = []

    for doc in documents:
        chunks = chunk_text(doc["text"])

        for chunk_index, chunk in enumerate(chunks):
            all_chunks.append({
                "text": chunk,
                "chunk_index": chunk_index,
                "file_name": doc["file_name"],
                "file_path": doc["file_path"]
            })

    chunk_texts = [chunk["text"] for chunk in all_chunks]

    embeddings = generate_embeddings(chunk_texts)

    vector_store = VectorStore() 
    vector_store.create_collection()
    vector_store.insert_embeddings(all_chunks, embeddings)

    return {
        "status": "Ingestion completed",
        "documents": len(documents),
        "chunks": len(all_chunks)
    }