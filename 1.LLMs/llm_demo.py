from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-4-argon", temperature=0.2, max_output_tokens=256)

result = llm.invoke("what is the capital of France?")

print(result.content);
