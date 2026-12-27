from rag.retriever import retrieve_context

question = "Explain the purpose of tm1s.log."

chunks = retrieve_context(question)

print("Retrieved chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):

    print(f"\nChunk {i}")

    print("Score:", chunk["score"])
    print("Source:", chunk["source"])
    print("Page:", chunk["page_number"])
    print("Content:", chunk["text"])

    print("-" * 80)