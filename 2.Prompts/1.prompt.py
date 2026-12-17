from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()


llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
st.header("Research tool");
user_input = st.text_input("Enter your question here:")

if st.button("Submit"):
    result = llm.invoke(user_input)
    st.write(result.content)
