
from rag.retriever import retrieve_context
from rag.generator import generate_answer


def rag_chatbot(question, history=None):

    # Step 1: Retrieve relevant document chunks
    retrieved_chunks = retrieve_context(
        question,
        top_k=5
    )

    # Step 2: Check retrieval results
    if not retrieved_chunks:

        return (
            "I couldn't find relevant information "
            "in the knowledge base."
        )

    # Step 3: Generate grounded answer
    answer = generate_answer(
        question,
        retrieved_chunks,
        history
    )

    # Step 4: Prepare source references
    sources = "\n\n**Sources:**\n"

    unique_sources = set()

    for chunk in retrieved_chunks:

        source_reference = (
            chunk["source"],
            chunk["page_number"]
        )

        if source_reference not in unique_sources:

            unique_sources.add(source_reference)

            sources += (
                f"- {chunk['source']}, "
                f"Page {chunk['page_number']}\n"
            )

    return answer + sources
