from ddgs import DDGS
from langchain_core.tools import tool
from langchain_core.prompts import PromptTemplate
import requests
from langchain.agents import AgentState, create_agent
from langchain_classic import hub
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

@tool
def duckduckgo_search(query: str) -> str:
    """Search the web using DuckDuckGo for current information."""
    results = DDGS().text(query, max_results=5)
    return "\n\n".join(
        f"{r['title']}: {r['body']} ({r['href']})" for r in results
    )

@tool
def get_weather_data(city:str)->str:
    """This toll fetched the current weather data for given city  
    """
    url=f"https://api.apilayer.net/weatherstack/current?access_key=33ccf0311cbc6599be5901da4121d4ec&query={city}"
    response = requests.get(url)
    return response.json();




llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

template = """Answer the following questions as best you can. You have access to the following tools: {tools}, Tell about the indian constiution?"""
prompt = PromptTemplate.from_template(template)

agent = create_agent(
    model=llm,  # or your ChatModel instance
    tools=[duckduckgo_search,get_weather_data],
    debug=True,  # prints step-by-step execution details (replaces verbose=True)
)

result = agent.invoke({
    "messages": [{"role": "user", "content": " what is capital of pakistan & what is the temperature of delhi india"}]
})

print(result["messages"][-1].content)