from langchain_community.tools import ShellTool
from langchain_experimental.llm_bash.bash import BashProcess

bash = BashProcess()
shell_tool = ShellTool(process=bash)

print(shell_tool.invoke({"commands": ["echo Hello World"]}))