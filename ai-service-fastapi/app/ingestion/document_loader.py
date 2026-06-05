from pathlib import Path
from app.ingestion.loader import load_text_file

class DocumentLoader:
    def load_documents(self, folder_path: str) -> str:
        documents = []

        for file_path in Path(folder_path).glob("*.txt"):
            text = load_text_file(file_path)

            documents.append({
                "file_name": file_path.name,
                "file_path": str(file_path),
                "text": text
            })
        
        return documents