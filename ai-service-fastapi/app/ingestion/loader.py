def load_text_file(file_path: str) -> str:
    with open(file_path, "r") as file:
        return clean_text(file.read())

def clean_text(text: str) -> str:
    return " ".join(text.split())    