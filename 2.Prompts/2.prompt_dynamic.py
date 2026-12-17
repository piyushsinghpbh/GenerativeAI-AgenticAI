from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()


llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
st.header("Research tool");
paper_input = st.selectbox("Select a paper:", ["Attention is all you need", "Bert: Pre-training of Deep Bidirectional Transformers for Language Understanding", "GPT-3: Language Models are Few-Shot Learners"])

style_input = st.selectbox("Select a style:", ["Summary", "Key Points", "Detailed Explanation"])

length_input = st.selectbox("Select length:", ["Short(100 words)", "Medium(200 words)", "Long(300 words)"])


template = PromptTemplate (
    input_variables=["paper", "style", "length"],   
    template="Please provide a {style} of the paper '{paper}' in {length}."
)

prompt = template.invoke({"paper": paper_input, "style": style_input, "length": length_input})

if st.button("Submit"):
    result = llm.invoke(prompt)
    st.write(result.content)
