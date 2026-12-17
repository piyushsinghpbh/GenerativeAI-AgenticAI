from langchain_core.tools import tool,Tool
from langchain_core.messages import BaseMessage, HumanMessage,AIMessage,ToolMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


@tool
def mutiply(a:int, b: int)-> int:
    """Given two number a and b and return the product of the two numbers """ 
    return a*b

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

llm_with_tool = llm.bind_tools([mutiply])


query = HumanMessage("what is mutiplication of 5 and 10");

message: list[BaseMessage] = [query]


result = llm_with_tool.invoke(message);
message.append(result)

tool_result =mutiply.invoke(result.tool_calls[0])
message.append(tool_result)

result = llm_with_tool.invoke(message)

print(result.content)


