from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv


load_dotenv()

llm= HuggingFaceEndpoint(repo_id="LiquidAI/LFM3-1.7B",task="text-generation",huggingfacehub_api_token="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")
model= ChatHuggingFace(llm=llm)

result = model.invoke("what is the capital of India?")

print(result.content)
