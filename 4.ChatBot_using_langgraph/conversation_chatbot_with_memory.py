from langgraph.graph import StateGraph, START,END
from typing import TypedDict,Annotated
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph.message import add_messages
from langchain_core.runnables import RunnableConfig

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage],add_messages]

def chat_node (state:ChatState):
    message= state.get('messages')
    response = llm.invoke(message)
    return {'messages':[response]}


graph = StateGraph(ChatState)

memory_saver= MemorySaver()

graph.add_node('chat_node', chat_node)

graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)

chatBot= graph.compile(checkpointer=memory_saver)

thread_id ='1'

while True:
    user_message = input ('Type Here:')
    print('User:', user_message)

    if user_message.strip().lower() in ['exit','quit','end']:
        break

    config = RunnableConfig(configurable={"thread_id": "1"})

    intial_state: ChatState = {'messages': [HumanMessage(content=user_message)]}
    response = chatBot.invoke(intial_state, config=config)
    print('AI Reponse:', response['messages'][-1].content)