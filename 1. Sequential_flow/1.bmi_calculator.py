from langgraph.graph import END, START, StateGraph
from typing import NotRequired, TypedDict
from IPython.display import Image, display


#Define state
class BMIState(TypedDict):
    weight_kg: float
    height_m: float
    bmi: NotRequired[float]
    category: NotRequired[str]

#Define graph
graph = StateGraph(BMIState)

def calculate_BMI(state:BMIState) -> BMIState:
    weight = state['weight_kg']
    height = state['height_m']
    bmi = weight/(height**2)
    state['bmi']= round(bmi,2)
    return state

def categorize_BMI(state:BMIState) -> BMIState:   
    bmi = state.get('bmi')
    if bmi is None:
        return state
    if bmi < 18.5:
        state['category'] = 'Underweight'
    elif 18.5< bmi < 25:
        state['category'] = 'Normal weight'
    elif 25< bmi < 30:
        state['category'] = 'Overweight'
    else:
        state['category'] = 'Obese'
    return state

#Add nodes to graph
graph.add_node('calculate_BMI',calculate_BMI)
graph.add_node('categorize_BMI',categorize_BMI)

#Add edges to the graph
graph.add_edge(START, 'calculate_BMI')
graph.add_edge('calculate_BMI', 'categorize_BMI')
graph.add_edge('categorize_BMI', END)

#Compile the graph
workflow = graph.compile() 

#Execute the graph
initial_state: BMIState = {'weight_kg': 80, 'height_m': 1.74}
final_state = workflow.invoke(initial_state)

print(final_state)
print(workflow.get_graph().draw_ascii())