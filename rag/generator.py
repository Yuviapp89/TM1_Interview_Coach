
from config import client, LLM_MODEL
from utils.prompts import SYSTEM_PROMPT


def generate_answer(question, retrieved_chunks, history=None):

    # Step 1: Prepare retrieved context
    context_parts = []

    for i, chunk in enumerate(retrieved_chunks, start=1):

        context_parts.append(
            f"""
            Chunk {i}
            Source: {chunk['source']}
            Page: {chunk['page_number']}
            Content: {chunk['text']}
            """
        )

    context = "\n\n".join(context_parts)

    # Step 2: Initialize conversation messages
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    # Step 3: Include previous conversation history
    if history:

        for message in history[-6:]:

            if (
                isinstance(message, dict)
                and message.get("role") in ["user", "assistant"]
                and isinstance(message.get("content"), str)
            ):
                messages.append({
                    "role": message["role"],
                    "content": message["content"]
                })

    # Step 4: Add current question and retrieved context
    messages.append({
        "role": "user",
        "content": f"""
        Retrieved Document Context:

        {context}

        Current Question:

        {question}

        Answer based on the retrieved context.
        """
    })

    # Step 5: Generate answer using OpenAI
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=messages,
        temperature=0.2
    )

    return response.choices[0].message.content
