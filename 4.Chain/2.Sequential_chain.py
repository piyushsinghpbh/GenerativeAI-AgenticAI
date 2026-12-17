from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

my_prompt_1 = PromptTemplate(
    input_variables=["question"],
    template="You are a helpful assistant. Please answer the following question: {question}"
)

my_prompt_2 = PromptTemplate(
    input_variables=["text"],
    template="Generate a 5 pointer summary from the text as {text}"
)

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
output_parser = StrOutputParser()

chain = my_prompt_1 | llm | output_parser | my_prompt_2 | llm | output_parser
result = chain.invoke({"question": "Write summary in 100 words about AI bubble?"})
print(result)
chain.get_graph().print_ascii()