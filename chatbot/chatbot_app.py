# IMPORT
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# use this library only for ollama model
from langchain_community.llms import Ollama


import streamlit as st

# LOAD ENV
from dotenv import load_dotenv
load_dotenv()

import os
print("OPENAI:", os.getenv("OPENAI_API_KEY"))
print("LANGSMITH:", os.getenv("LANGSMITH_API_KEY"))

# API KEY SETUP
# os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")

# langsmit tracking
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGSMITH_API_KEY")

# PROMPT
prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. Please respond to user queries clearly."),
        ("user","Question:{question}")
    ]
)

# streamlit
st.title("langchain Demo with Naman  LLama API")
input_text = st.text_input("search the topic you want")

# model setup --> This is the brain/Main part
# llm = ChatOpenAI(model="gpt-4o-mini")  # this is for openAI

llm = Ollama(model="llama2") # this is for ollama

# outputparser -->convert response from AI into string format(plain text)
output_parser = StrOutputParser()

# chain --> show the flow 
chain = prompt|llm|output_parser

# excecution -->checked user is write something or not
if input_text:
    st.write(chain.invoke({"question":input_text}))