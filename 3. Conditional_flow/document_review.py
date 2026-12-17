from langgraph.graph import END, START, StateGraph
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import NotRequired, TypedDict,Literal
from pydantic import BaseModel, Field

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

class SentimentSchema (BaseModel):
    sentiment: Literal['positive','negative']= Field(description="Sentiment of the review")

structured_llm_sentiment= llm.with_structured_output(SentimentSchema)

class DiagnosiSchema(BaseModel):
    issue_type : Literal["UX","Performance", "Bug","Support","Other"]= Field(description="The common issue type")
    tone : Literal["angry","frustrated","disappointed","calm"]= Field(description="The common issue type")
    urgency : Literal["low","medium","high"]= Field(description="The common issue priority level")

structured_llm_diagnosis= llm.with_structured_output(DiagnosiSchema)

class ReviewState(TypedDict):
    review: str
    sentiment: NotRequired[Literal["positive", "negative"]]
    diagnosis: NotRequired[DiagnosiSchema]
    response: NotRequired[str]



def find_sentiment(state: ReviewState):
    prompt =f"For the following review find out the sentiment \n {state["review"]}"
    sentiment = SentimentSchema.model_validate(structured_llm_sentiment.invoke(prompt)).sentiment
    return {'sentiment': sentiment}

def positive_response(state: ReviewState):
    prompt = f"""Write a warm thank you in the response to this review: \n\n\"{state['review']}\"\n
    Also kindly ask the user to leave feedback on our website"""
    response = llm.invoke(prompt).content
    return {'response': response}

def run_diagnosis(state:ReviewState):
    prompt = f"""Diagnosis this negative review :\n\n{state['review']}\n
    Return issue type tone and urgency."""
    diagnosis = structured_llm_diagnosis.invoke(prompt)
    return {'diagnosis': diagnosis}

def negative_response(state: ReviewState):
    diagnosis = state.get('diagnosis')
    if diagnosis is None:
        raise ValueError("Diagnosis is required to generate a negative response")
    prompt = f"""You are a support assistance
    The user had a {diagnosis.issue_type} issue, sounded {diagnosis.tone} and marked urgency as {diagnosis.urgency}.
    Write an empathetic, resolution message"""
    response = llm.invoke(prompt).content
    return {'response': response}

def check_sentiment(state:ReviewState)-> Literal["positive_response","run_diagnosis"]:
    if state.get('sentiment') == 'positive':
        return 'positive_response'
    else :
        return 'run_diagnosis'


graph = StateGraph(ReviewState)
graph.add_node('find_sentiment', find_sentiment)
graph.add_node('positive_response', positive_response)
graph.add_node('run_diagnosis', run_diagnosis)
graph.add_node('negative_response', negative_response)

graph.add_edge(START, 'find_sentiment')
graph.add_conditional_edges('find_sentiment',check_sentiment)
graph.add_edge('run_diagnosis','negative_response')

graph.add_edge('negative_response',END)
graph.add_edge('positive_response',END)

workflow= graph.compile()

#initial_state: ReviewState = {'review': 'I’ve been using product for 6 month now, and it has exceeded my expectations. What stands out most is , which makes daily task much easier. The product feels durable and well-made.'}

initial_state: ReviewState = {'review':" Disappointed with this product. It worked fine at first, but after 1 week, [describe issue, e.g., it stopped charging / the material started peeling]. For the price, I expected much better durability. Unfortunately, I wouldn't recommend this."}


reponse = workflow.invoke(initial_state)
print(reponse['response'])

print(workflow.get_graph().draw_ascii())

