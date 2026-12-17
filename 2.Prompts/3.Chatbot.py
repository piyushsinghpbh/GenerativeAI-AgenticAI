from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()


llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

chat_history = []
while True:
    user_input = input("Enter your question here: ")
    chat_history.append({"role": "user", "content": user_input})
    if user_input.lower() == "exit":
        break
    result = llm.invoke(chat_history)
    chat_history.append({"role": "assistant", "content": result.content})
    print("Model Response:", result.content)

