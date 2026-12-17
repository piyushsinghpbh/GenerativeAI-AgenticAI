from langchain_community.document_loaders import CSVLoader

csv_loader = CSVLoader("sample.csv")
docs = csv_loader.load()
print(type(docs))
print(docs[0])