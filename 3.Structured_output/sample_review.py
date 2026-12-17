from dotenv import load_dotenv
from langchain_groq import ChatGroq
from typing import TypedDict, List

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

class Review(TypedDict):
    title: str
    content: str
    rating: int

structured_model = llm.with_structured_output(Review)

result = structured_model.invoke("Please provide a review for the movie 'Inception'.")
print(result[''])