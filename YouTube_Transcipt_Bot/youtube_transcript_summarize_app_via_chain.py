from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()


#### 1. Indexing(Document Ingestion) ####
######################################## Youtube Transcript response from the API ######################################################################

video_id = "LPZh9BOjkQs"
try:
    transcript_list = YouTubeTranscriptApi().fetch(video_id, languages=['en'])
    transcript = " ".join(chunk.text for chunk in transcript_list)
    #print(transcript)
    #print(transcript_list)
except TranscriptsDisabled:
    print("No caption availale for this video")



######## 2. Indexing (Text Splitting)########

splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 100)
chunks= splitter.create_documents([transcript])
#print(len(chunks))


####### 3. Indexing (Embedding generation and store to vector DB) #######
embeddings = FastEmbedEmbeddings(model_name="BAAI/bge-small-en-v1.5")
vector_store = FAISS.from_documents(chunks,embeddings); 

#print(vector_store.index_to_docstore_id)

##### Retriever making #####################
retriver = vector_store.as_retriever(search_type ="similarity", search_kwargs={"k":4})
##print(retriver.invoke("What is deep mind"))

prompt = PromptTemplate(
    template="""You are a helpful assistent. 
    Answer only from the provided transcript context. 
    If the context is insufficient, just day you don't know
    {context}
    Question:{question}
    """, 
    input_variables=['context','question']
)



from langchain_core.runnables import RunnableParallel,RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
def format_docs(retrieved_doc):
    context_text = "\n\n".join(doc.page_content for doc in retrieved_doc)
    return context_text

parallel_chain = RunnableParallel({
    'context' : retriver| RunnableLambda(format_docs),
    'question': RunnablePassthrough()
 }
)

main_chain = parallel_chain|prompt|llm| StrOutputParser()

result = main_chain.invoke("Summarize the doc in 100 words")

print(result)












