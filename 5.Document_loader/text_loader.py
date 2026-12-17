from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

load_dotenv()


text_loader= TextLoader("cricket.txt", encoding="utf-8")

docs = text_loader.load()

print(type(docs))
print(len(docs[0].page_content))
print(docs[0].metadata)
print(docs[0].page_content)

prompt = PromptTemplate(
    input_variables=["text"],
    template="Generate a 5 pointer summary from the text with counting tabs:  {text}"
)

model = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

chain = prompt | model | StrOutputParser()

response = chain.invoke({"text": docs[0].page_content})
print("####################################################################################################")
print(response)
