from langgraph.graph import StateGraph, START,END
from typing import TypedDict,Annotated
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3

db_conn = sqlite3.connect("chatbot_history.db", check_same_thread=False)
sqlLite_saver= SqliteSaver(db_conn)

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

checkpointer=sqlLite_saver

chatBot= graph.compile(checkpointer=sqlLite_saver)

def retrieve_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):
        configurable = checkpoint.config.get('configurable') or {}
        thread_id = configurable.get('thread_id')
        if thread_id is not None:
            all_threads.add(thread_id)
    return list(all_threads)





