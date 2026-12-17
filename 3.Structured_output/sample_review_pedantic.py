from langchain_groq import ChatGroq
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()
model = ChatGroq(model="openai/gpt-oss-120b", temperature=0)


class Review(BaseModel):
  summary: str = Field(description="A brief summary of the review")
  sentiment: str = Field(
      description="Sentiment of the review: positive, negative, or neutral"
  )


structured_model = model.with_structured_output(Review)
result = structured_model.invoke(
    "Please provide a review for the movie Inception."
)
print(result.summary)
print(result.sentiment)