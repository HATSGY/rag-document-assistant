
import chromadb


# Create persistent ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")


# Create or access collection
collection = client.get_or_create_collection(
    name="document_collection"
)


def store_embeddings(chunks, embeddings, filename):

    for i, chunk in enumerate(chunks):

        collection.add(
            ids=[f"{filename}_{i}"],
            documents=[chunk],
            embeddings=[embeddings[i].tolist()],
            metadatas=[{
                "source": filename,
                "chunk": i
            }]
        )

    print("Embeddings stored successfully!")



def search_documents(query_embedding, n_results=3):

    total_documents = collection.count()

    if total_documents == 0:
        return None

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=min(n_results, total_documents),
        include=[
            "documents",
            "metadatas",
            "embeddings",
            "distances"
        ]
    )

    return results

