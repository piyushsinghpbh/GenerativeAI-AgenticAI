from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="Who won the IPL in 2020?"),
]

result = llm.invoke(messages)
messages.append(AIMessage(content=result.content))

print("\nConversation History:")
for message in messages:
    print(f"{message.type.capitalize()}: {message.content}")    