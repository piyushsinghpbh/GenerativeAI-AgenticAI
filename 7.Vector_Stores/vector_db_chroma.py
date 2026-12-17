from langchain_chroma import Chroma
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
from langchain_core.documents import Document

embeddings = FastEmbedEmbeddings(model_name="BAAI/bge-small-en-v1.5")

kohli_doc = Document(
    page_content=(
        "Virat Kohli is an Indian international cricketer and former all-format. captain widely regarded as one of the greatest batters in cricket history.Born on November 5, 1988, in Delhi, he rose to prominence after captaining India to victory in the 2008 ICC Under-19 World Cup and went on to redefine modern batting consistency and fitness standards in Indian cricket."),
    metadata={"team": "RCB"},
)


rohit_doc = Document(
    page_content=(
        "Rohit Sharma is an Indian international cricketer and former all-format captain widely regarded as one of the greatest white-ball openers in cricket history. Born on April 30, 1987, in Nagpur, he rose to prominence after winning the inaugural 2007 ICC World T20 and went on to captain India to victory in the 2024 T20 World Cup and 2025 Champions Trophy while setting records for the most international sixes and three ODI double-centuries."
    ),
    metadata={"team": "MI"},
)

from langchain_core.documents import Document

bumrah_doc = Document(
    page_content=(
        "Jasprit Bumrah is an Indian international cricketer widely regarded as one of "
        "the greatest all-format fast bowlers in cricket history. Born on December 6, 1993, "
        "in Ahmedabad, he rose to prominence through his unique sling-arm action and "
        "pinpoint yorkers in the IPL before becoming the first bowler to reach No. 1 in "
        "the ICC rankings across all three formats and playing a match-winning role in "
        "India's 2024 and 2026 T20 World Cup triumphs."
    ),
    metadata={"team": "MI"},
)


docs=[kohli_doc,rohit_doc,bumrah_doc]


vector_store = Chroma(
        embedding_function= embeddings,
        persist_directory='chroma_db',
        collection_name='sample'
)

vector_store.add_documents(docs)

data= vector_store.get(include=['embeddings','documents', 'metadatas'])

print(data)
print("Vector count:", data["ids"])
print("Embedding dimension:", data["embeddings"][0])

print(vector_store.similarity_search(query="who are batsman among them",k=1))