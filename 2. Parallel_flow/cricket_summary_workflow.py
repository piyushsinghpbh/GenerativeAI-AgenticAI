from langgraph.graph import END, START, StateGraph
from typing import NotRequired, TypedDict
from IPython.display import Image, display


#Define state
class BatsmanState(TypedDict):
    runs : int 
    balls : int
    number_of_fours: int
    number_of_sixes: int

    strike_rate: NotRequired[float]
    ballper_boundary : NotRequired[float]
    bounday_percentage: NotRequired[float]
    summary : NotRequired[str]

#Define graph
graph = StateGraph(BatsmanState)

def calculate_strike_rate(state:BatsmanState) :
    run_total= state['runs']
    balls_total = state['balls']
    strike_rate = (run_total/balls_total)*100  
    return {'strike_rate':strike_rate}

def categorize_ballper_boundary(state:BatsmanState):   
    total_fours= state['number_of_fours']
    balls_total = state['balls']
    ballper_boundary = balls_total / total_fours
    return {'ballper_boundary':ballper_boundary}

def categorize_bounday_percentage(state:BatsmanState):   
    run_total= state['runs']
    total_fours= state['number_of_fours']
    bounday_percentage = (total_fours/ run_total)*100
    return {'bounday_percentage': bounday_percentage}

def return_summary(state:BatsmanState) :
    summary = f"""Strike-rate = {state.get('strike_rate')}, Ball per boundary = {state.get('ballper_boundary')}, Boundary percentage = {state.get('bounday_percentage')}"""
    return {'summary': summary}            

#Add nodes to graph
graph.add_node('SR',calculate_strike_rate)
graph.add_node('bpb',categorize_ballper_boundary)
graph.add_node('bounday_per',categorize_bounday_percentage)
graph.add_node('summary',return_summary)



#Add edges to the graph
graph.add_edge(START, 'SR')
graph.add_edge(START, 'bpb')
graph.add_edge(START, 'bounday_per')
graph.add_edge('SR', 'summary')
graph.add_edge('bpb', 'summary')
graph.add_edge('bounday_per', 'summary')
graph.add_edge('summary', END)

#Compile the graph
workflow = graph.compile() 

#Execute the graph
initial_state: BatsmanState = {'runs': 80, 'balls': 50, 'number_of_fours': 10, 'number_of_sixes': 2}
final_state = workflow.invoke(initial_state)

print(final_state['summary'])
print(workflow.get_graph().draw_ascii())