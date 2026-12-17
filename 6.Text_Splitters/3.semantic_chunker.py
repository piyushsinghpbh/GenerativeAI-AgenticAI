from langchain_experimental.text_splitter import SemanticChunker
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings


embeddings = FastEmbedEmbeddings(model_name="BAAI/bge-small-en-v1.5")

text_splitter = SemanticChunker(
    embeddings=embeddings,
    breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=1.0
)

sample_text = """
The SemanticChunker is a text splitting tool that uses embeddings to identify semantic breakpoints in text. It is designed to split text into smaller chunks based on the semantic meaning of the content, rather than just splitting by character count or sentence boundaries. This allows for more meaningful and contextually relevant chunks of text, which can be useful for various natural language processing tasks such as information retrieval, summarization, and question answering.
The SemanticChunker works by first generating embeddings for the input text using a specified embedding model. It then analyzes the embeddings to identify points in the text where the semantic meaning changes significantly, indicating a natural breakpoint. The identified breakpoints are used to split the text into smaller chunks, which can then be processed or analyzed further.
The SemanticChunker can be customized with different embedding models and parameters to suit specific use cases.  

Key highlights include explicit lazy imports via the new lazy keyword,which delays module loading to speed up application startup times. It also introduces built-in frozendict and sentinel objects, sets UTF-8 as the default text encoding, allows unpacking inside comprehensions, and adds a new profiling package featuring the Tachyon sampling profiler. Available on Python.org, this release receives full bugfix support until 2028 and security updates through October 2031.

A dynamic prompt is an AI instruction template that automatically changes at runtime by inserting real-time data, user variables, or conversation context before being sent to a language model. Unlike a static prompt—which uses the exact same hardcoded text every time—a dynamic prompt adapts on the fly to fit the specific user and situation."""


docs = text_splitter.create_documents([sample_text])


print(docs[0].page_content)

print("##############################################################################################")

print(docs[1].page_content)

print("##############################################################################################")

print(docs[2].page_content)