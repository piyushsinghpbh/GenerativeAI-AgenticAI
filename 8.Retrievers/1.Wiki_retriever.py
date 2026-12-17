from langchain_community.retrievers import WikipediaRetriever
import wikipedia


retriever = WikipediaRetriever(top_k_results=2, lang='en')
query = "tell about the narendra modi"

docs=retriever.invoke(query)

print(docs)