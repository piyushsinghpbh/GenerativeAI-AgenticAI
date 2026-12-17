from typing import Annotated

from langchain_core.tools import tool,Tool,InjectedToolArg
from langchain_core.messages import BaseMessage, HumanMessage,AIMessage,ToolMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import requests

load_dotenv()

@tool
def get_conversion_rate(base_currency:str, target_currency:str):
    """This function fetches the currency conversion b/w a given base currency """
    url = f"https://v6.exchangerate-api.com/v6/a69faf2a0dade93198d9a730/pair/{base_currency}/{target_currency}"
    response = requests.get(url)
    return response.json();

@tool
def convert_base_Value(base_currency_value:int,conversion_rate:float)-> float:
    """Given a currency rate this function calculate the target currency value from a given base currency by mutiplying 
    base_currency_value with conversion_rate"""
    return base_currency_value*conversion_rate

query = HumanMessage("what is conversion value of 100USD in to INR ");

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
tools = [convert_base_Value,get_conversion_rate]

llm_with_tools= llm.bind_tools(tools)
#print(llm_with_tools)
message: list[BaseMessage] = [query]
ai_response = llm_with_tools.invoke(message);
message.append(ai_response)
tool_msg = get_conversion_rate.invoke(ai_response.tool_calls[0])
message.append(tool_msg)
ai_response_2 = llm_with_tools.invoke(message)
tool_msg_1= convert_base_Value.invoke(ai_response_2.tool_calls[0])
message.append(tool_msg_1)


result = llm_with_tools.invoke(message)

print(result.content)