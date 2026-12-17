from langgraph.graph import StateGraph, START,END
from typing import TypedDict,Annotated
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver

memory_saver= MemorySaver()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage],add_messages]

def chat_node (state:ChatState):
    message= state.get('messages')
    response = llm.invoke(message)
    return {'messages':[response]}

thread_id ='1'
graph = StateGraph(ChatState)

graph.add_node('chat_node', chat_node)

graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)



chatBot= graph.compile(checkpointer=memory_saver)





