from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

my_prompt = PromptTemplate(
    input_variables=["question"],
    template="You are a helpful assistant. Please answer the following question: {question}"
)

output_parser = StrOutputParser()

chain = my_prompt | llm | output_parser

result = chain.invoke({"question": "Write summary in 100 words about India's growth?"})

print(result)