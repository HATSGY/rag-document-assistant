
import os
import numpy as np
from dotenv import load_dotenv
from google import genai

from embeddings import generate_query_embedding
from vector_store import search_documents

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)

SIMILARITY_THRESHOLD = 0.35


def retrieve_documents(query):

    query_embedding = generate_query_embedding(query)

    results = search_documents(query_embedding, n_results=3)

    if not results or not results["documents"][0]:
        return []

    passages = []

    for i, chunk in enumerate(results["documents"][0]):

        document_embedding = np.array(
            results["embeddings"][0][i]
        )

        query_vector = np.array(query_embedding)

        similarity = np.dot(
            query_vector, document_embedding
        ) / (
            np.linalg.norm(query_vector)
            * np.linalg.norm(document_embedding)
        )

        if similarity >= SIMILARITY_THRESHOLD:

            passages.append({
                "text": chunk,
                "source": results["metadatas"][0][i]["source"],
                "chunk": results["metadatas"][0][i]["chunk"],
                "similarity": float(similarity)
            })

    return passages


def generate_answer(query):

    passages = retrieve_documents(query)

    if not passages:
        return (
            "This information is not available in the provided documents.",
            []
        )

    context = "\n\n".join(
        passage["text"] for passage in passages
    )

    prompt = f"""
    You are a document-based AI assistant.

    Answer using ONLY the provided context.

    Rules:
    1. Do not use outside knowledge.
    2. Do not invent facts.
    3. If the context does not answer the question,
       say the information is not available.
    4. Give a clear and simple answer.

    CONTEXT:
    {context}

    QUESTION:
    {query}

    ANSWER:
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    answer = response.text

    return answer, passages
