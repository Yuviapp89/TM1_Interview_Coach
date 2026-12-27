
from config import (
    client,
    index,
    EMBEDDING_MODEL,
    NAMESPACE,
    TOP_K
)


def retrieve_context(question, top_k=TOP_K):

    # Step 1: Generate query embedding
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=question
    )

    query_embedding = response.data[0].embedding

    # Step 2: Search existing Pinecone index
    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        namespace=NAMESPACE,
        include_metadata=True
    )

    # Step 3: Extract relevant document chunks
    retrieved_chunks = []

    for match in results.matches:

        metadata = match.metadata or {}

        text = metadata.get("text", "")

        if text and text.strip():

            retrieved_chunks.append({
                "text": text,
                "source": metadata.get(
                    "source", "Unknown"
                ),
                "page_number": metadata.get(
                    "page_number", "Unknown"
                ),
                "score": match.score
            })

    return retrieved_chunks
