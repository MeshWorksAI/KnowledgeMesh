from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_response(question: str, context_chunks: list) -> str:
    context = "\n".join(context_chunks)
    prompt = f"""
    You are a helpful AI assistant.

    Answer the question using ONLY the context below.

    Rules:
    - Each statement MUST be supported by a citation.
    - Use citations with spaces, like [1] [2], immediately after the sentence they support.
    - Do NOT include a citation unless it directly supports the statement.
    - If multiple sources support a statement, include all relevant citations.
    - If the answer is not in the context, say: "I don't know based on the provided context."
    - Do not make up information.

    Context:
    {context}

    Question: 
    {question}

    Answer:
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content