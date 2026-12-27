from rag.chatbot import rag_chatbot

question = "Explain the purpose of tm1server.log."

answer = rag_chatbot(question)

print("\nTM1 INTERVIEW CHATBOT RESPONSE")
print("=" * 60)

print(answer)