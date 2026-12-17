from langgraph.graph import StateGraph,END, START
from langchain_groq import ChatGroq

from typing import NotRequired, TypedDict
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

class LLMQAState(TypedDict):
    question: str
    answer : str

def call_llm_qa(state: LLMQAState) -> LLMQAState:
    question_str = state['question']

    prompt = f"Answer the following question {question_str}"

    answer_response = llm.invoke(prompt);

    state['answer'] = answer_response.text

    return state


graph = StateGraph(LLMQAState)

graph.add_node('call_llm',call_llm_qa)


graph.add_edge(START,'call_llm')
graph.add_edge('call_llm',END)

workflow = graph.compile() 

#Execute the graph
initial_state: LLMQAState = {
    'question': 'Write a 100 word essay about india',
    'answer': '',
}
final_state = workflow.invoke(initial_state)

print(final_state['answer'])
print(workflow.get_graph().draw_ascii())