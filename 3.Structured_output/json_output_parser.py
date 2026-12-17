from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

output_parser = JsonOutputParser()
my_prompt = PromptTemplate(
    template="""Write 100 words summary about india: {formatted_instructions}""",
    input_variables=[],
    partial_variables={"formatted_instructions": output_parser.get_format_instructions()}
)



result = llm.invoke(my_prompt.format())
print(result)