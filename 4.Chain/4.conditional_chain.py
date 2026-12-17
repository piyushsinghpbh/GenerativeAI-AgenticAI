from langchain_core.runnables import RunnableBranch, RunnableLambda, RunnableSequence
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser
from langchain_core.prompts import PromptTemplate
from typing import Literal
from pydantic import BaseModel, Field

load_dotenv()

my_prompt_1 = PromptTemplate(
    input_variables=["question"],
    template="You are a helpful assistant. Please answer the following question: {question}"
)

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

class Feedback(BaseModel):
    sentiment: Literal['positive', 'negative']= Field(description="The sentiment of the feedback, either 'positive' or 'negative'.")

output_parser = StrOutputParser()
pydantic_output_parser = PydanticOutputParser(pydantic_object=Feedback)


my_prompt_1 = PromptTemplate(
 
    template="Classify the positive and negative sentiment in the following text: {feedback} with {format_instructions}",
       input_variables=["feedback"],
        partial_variables={'format_instructions': pydantic_output_parser.get_format_instructions}
)

my_prompt_2 = PromptTemplate(
 
    template="Write an appropriate response to the positive feedback: {feedback}",
       input_variables=["feedback"],
)

my_prompt_3 = PromptTemplate(
 
    template="Write an appropriate response to the negative feedback: {feedback}",
       input_variables=["feedback"],
)

classifiedchain = my_prompt_1 | llm | pydantic_output_parser

branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive", my_prompt_2 | llm | output_parser),
    (lambda x: x.sentiment == "negative", my_prompt_3 | llm | output_parser),
    RunnableLambda(lambda x: "Could not classify sentiment"),  # Required default fallback
)

chain = classifiedchain | branch_chain

result = chain.invoke({"feedback": "I love this product!"})
print(result)

classifiedchain.get_graph().print_ascii()