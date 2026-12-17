from langchain_core.runnables import RunnableParallel, chain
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
    input_variables=[],
    template="Generate a 5 question quiz from the text topic AI bubble? "
)

my_prompt_3 = PromptTemplate(
    input_variables=["notes", "quiz"],
    template="Merge the notes and quiz into a single document as -> {notes} {quiz}"
)

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
output_parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'notes': my_prompt_1 | llm | output_parser, 
    'quiz': my_prompt_2 | llm | output_parser})   

merge_chain = my_prompt_3 | llm | output_parser

chain = parallel_chain | merge_chain

result = chain.invoke({"question": "Write summary in 100 words about AI bubble?"})

print(result)
chain.get_graph().print_ascii()