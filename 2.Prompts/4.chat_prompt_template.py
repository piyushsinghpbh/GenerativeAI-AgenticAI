from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage,AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful {domain} expert."),
    ("human",   "Expain the following concept in simple terms: {concept}")
])

prompt = chat_prompt.invoke({'domain': "cricket", 'concept': "dusra"})
print("Prompt:", prompt)
result = llm.invoke(prompt)

print("Model Response:", result.content)
