from config import client, index, NAMESPACE, EMBEDDING_MODEL

# Test OpenAI embeddings
response = client.embeddings.create(
    model=EMBEDDING_MODEL,
    input="IBM Planning Analytics interview preparation"
)

print("Embedding model: ", EMBEDDING_MODEL)

print(
    "Embedding dimension:",
    len(response.data[0].embedding)
)

# Test Pinecone
stats = index.describe_index_stats()

print("Index dimension:", stats.dimension)
print("Total vectors:", stats.total_vector_count)

if NAMESPACE in stats.namespaces:
    print(
        "Namespace vector count:",
        stats.namespaces[NAMESPACE].vector_count
    )
else:
    print("Namespace not found!")