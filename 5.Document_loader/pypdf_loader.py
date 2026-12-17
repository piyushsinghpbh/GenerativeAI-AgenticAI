from langchain_community.document_loaders import PyPDFLoader

pdf_loader = PyPDFLoader("sample.pdf")

doc = pdf_loader.lazy_load()

print(doc[0].page_content)
print(doc[0].metadata)
