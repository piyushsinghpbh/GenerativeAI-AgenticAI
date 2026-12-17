from langchain_core.tools import BaseTool
from typing import Type
from pydantic import BaseModel,Field


class MultiplyInput(BaseModel):
    a:int = Field(description="The first number to add")
    b:int = Field(description="The second number to add")

class MultiplyTool(BaseTool):
    name: str = "multiply"
    description: str = "multiply two numbers"
    args_schema: type[BaseModel]= MultiplyInput

    def _run(self, a: int, b: int)-> int:
        return a*b

multiply_tool = MultiplyTool()
result = multiply_tool.invoke({'a':4,'b': 5})

print(result)
