from langgraph.graph import StateGraph, START,END
from typing import TypedDict,Annotated,NotRequired
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph.message import add_messages
from langchain_core.runnables import RunnableConfig

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

class JokeState(TypedDict):
    topic : str
    joke: NotRequired[str]
    explanation: NotRequired[str]

def genrate_joke (state:JokeState):
    topic= state.get('topic')
    joke = llm.invoke(f"Write a joke about topic :{topic}").content
    return {'joke':joke}


def explain_joke (state:JokeState):
    joke = state.get('joke')
    if joke is None:
        return {'explanation': 'No joke was generated.'}

    response = llm.invoke(f"You are joke expert. Explain the joke: {joke} in 1exi00 words").content
    return {'explanation': response}


graph = StateGraph(JokeState)
memory_saver= MemorySaver()
graph.add_node('gen_joke',genrate_joke)
graph.add_node('explain_joke',explain_joke)

graph.add_edge(START,'gen_joke')
graph.add_edge('gen_joke','explain_joke')
graph.add_edge('explain_joke',END)

chatBot= graph.compile(checkpointer=memory_saver)
thread_id ='1'

while True:
    user_message = input ('Joke on Topic:')
    print('User:', user_message)

    if user_message.strip().lower() in ['exit','quit','end']:
        break

    config = RunnableConfig(configurable={"thread_id": "1"})

    intial_state: JokeState = {'topic':user_message}
    response = chatBot.invoke(intial_state, config=config)
    print('Joke:', response['joke'])
    print('Joke Explanation:', response['explanation'])