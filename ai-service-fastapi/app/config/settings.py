import os

TOP_K = int(os.getenv("TOP_K", 3))
SCORE_THRESHOLD = float(os.getenv("SCORE_THRESHOLD", 0.30))
RERANK_TOP_K = int(os.getenv("RERANK_TOP_K", 3))