from langgraph.graph import StateGraph,END, START
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import NotRequired, TypedDict

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

class BlogState(TypedDict):
    title: str
    outline : str
    content :str

def call_llm_outline(state: BlogState) -> BlogState:
    title_str = state['title']
    prompt = f"Create the outline for the topic {title_str}"
    answer_response = llm.invoke(prompt);
    state['outline'] = answer_response.text
    return state

def call_llm_FinalContent(state: BlogState) -> BlogState:
    title_str = state['title']
    outline_str = state['outline']
    prompt = f"Write a detail blog on title {title_str} using the outline content as {outline_str}"
    answer_response = llm.invoke(prompt);
    state['content'] = answer_response.text
    return state

graph = StateGraph(BlogState)

graph.add_node('call_llm_ouLine',call_llm_outline)
graph.add_node('call_llm_content',call_llm_FinalContent)


graph.add_edge(START,'call_llm_ouLine')
graph.add_edge('call_llm_ouLine','call_llm_content')
graph.add_edge('call_llm_ouLine',END)

workflow = graph.compile() 

#Execute the graph
initial_state: BlogState = {
    'title': 'Ramayan',
    'outline': '',
    'content': ''
}

final_state = workflow.invoke(initial_state)
print(final_state['content'])
print(workflow.get_graph().draw_ascii())