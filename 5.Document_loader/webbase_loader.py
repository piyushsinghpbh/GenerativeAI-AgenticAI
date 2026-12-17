from langchain_community.document_loaders import WebBaseLoader

url="https://groww.in/calculators/home-loan-emi-calculator"

loader = WebBaseLoader(url)

docs = loader.load()

print(type(docs))
print(len(docs[0].page_content))

