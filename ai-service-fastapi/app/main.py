from fastapi import FastAPI
from pydantic import BaseModel
from app.ingestion.pipeline import run_pipeline
from app.retrieval.query_pipeline import search_documents
from app.retrieval.query_pipeline import search_and_answer

app = FastAPI()

class QueryResult(BaseModel):
    question: str

class AskRequest(BaseModel):
    question: str

@app.get("/")
def health_check():
    return {"status" : "KnowledgeMesh AI is running"}

@app.post("/ingest")
def ingest_document():
    result = run_pipeline("sample_docs")
    return result

@app.post("/search")
def search(request: QueryResult):
    return search_documents(request.question)

@app.post("/ask")
def ask(request: AskRequest):
    return search_and_answer(request.question)

@app.post("/debug-search")
def debug_search(request: QueryResult):
    return search_documents(request.question)

