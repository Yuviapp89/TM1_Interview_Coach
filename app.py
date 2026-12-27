
import gradio as gr

from rag.chatbot import rag_chatbot


def chat_interface(message, history):

    answer = rag_chatbot(
        question=message,
        history=history
    )

    return answer


demo = gr.ChatInterface(
    fn=chat_interface,

    title="IBM Planning Analytics Interview Coach",

    description=(
        "Ask IBM Planning Analytics technical questions. "
        "Answers are grounded in your existing Pinecone "
        "knowledge base."
    ),

    examples=[
        "Explain tm1server.log.",
        "What is the purpose of tm1s.cfg?",
        "Explain MDX in TM1.",
        "How do PAW Books work?",
        "How do you troubleshoot a TI process failure?",
        "How do you handle parallel TI execution?"
    ]
)


if __name__ == "__main__":

    demo.launch(
        share=False,
        debug=True
    )
