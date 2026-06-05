from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
import uuid

class VectorStore:
    def __init__(self):
        self.client = QdrantClient(host="localhost", port=6333)
        self.collection_name = "documents"

    def create_collection(self):
        self.client.recreate_collection (
            collection_name=self.collection_name,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE)
        )

    def insert_embeddings(self, chunks, embeddings):
        points = []

        for i, (chunk, vector) in enumerate(zip(chunks, embeddings)):
            points.append({
                "id": str(uuid.uuid4()),
                "vector": vector,
                "payload": {
                    "text": chunk["text"],
                    "chunk_index": chunk["chunk_index"],
                    "file_name": chunk["file_name"],
                    "file_path": chunk["file_path"]
                }
            })    
    
        self.client.upsert(
            collection_name = self.collection_name,
            points = points
        )

    def search(self, query_vector, limit: int = 3):
        results = self.client.query_points(
            collection_name = self.collection_name,
            query = query_vector,
            limit = limit,
            with_payload=True
        )
        return [ 
            {
                "score": result.score,
                "text": result.payload.get("text"),
                "chunk_index": result.payload.get("chunk_index"),
                "file_name": result.payload.get("file_name"),
                "file_path": result.payload.get("file_path")
            }
            for result in results.points
        ]