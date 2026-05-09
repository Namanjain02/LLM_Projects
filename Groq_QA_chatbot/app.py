# import streamlit as st
# import os
# # from langchain_openai import OpenAIEmbeddings
# from langchain_groq import ChatGroq

# from langchain_core.prompts import ChatPromptTemplate

# # from langchain_community.document_loaders import PyPDFLoader
# from langchain_community.document_loaders import PyPDFDirectoryLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_ollama import OllamaEmbeddings 
# from langchain_community.vectorstores import FAISS

# # from langchain.chains.combine_documents import create_stuff_documents_chain
# from langchain.chains.combine_documents import create_stuff_documents_chain
# from langchain.chains import create_retrieval_chain
# import time

# # NEW (compatible import)
# from langchain_core.runnables import RunnablePassthrough

# # set up api key
# from dotenv import load_dotenv
# load_dotenv()
# # os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")
# groq_api_key = os.getenv("GROQ_API_KEY")

# # create llm 
# llm = ChatGroq(
#     groq_api_key=groq_api_key,
#     model_nam="llama3-8b-8192"
# )

# # prompt define
# prompt = ChatPromptTemplate.from_template("""
#     Answer the question based on the provided context only
#     Please provide the most accurate answer based on the question
#     <context>{context}</context>
#     Questions:{input}
# """)

# # title
# st.title("Q&A Game with Naman")

# def vector_embedding():
#     if "vectorstores" not in st.session_state:

#         st.session_state.embeddings = OllamaEmbeddings() # define embeddings
#         st.session_state.loader = PyPDFDirectoryLoader("./Pdf_folder") #Data Ingestion
#         st.session_state.docs = st.session_state.loader.load() #document loading
#         st.session_state.splitter = RecursiveCharacterTextSplitter(chunk_size = 1000,chunk_overlap = 100) #chunk creation
#         final_documents = st.session_state.splitter.split_documents(st.session_state.docs) #splitting
#         st.session_state.vectorstores = FAISS.from_documents(final_documents,st.session_state.embeddings) #vector store

# # user input
# prompt1 = st.text_input("Enter your Question from Documents")

# # create a button
# if st.button("Document search"):  
#     vector_embedding()
#     st.write("vector Store DB is ready")

# if prompt1:
#     document_chain = create_stuff_documents_chain(llm,prompt) # create stuff
#     retriever = st.session_state.vectorstores.as_retriever() # retriever
#     retrieval_chain = create_retrieval_chain(retriever,document_chain) #retriever_chain
#     start = time.process_time()
#     response = retrieval_chain.invoke({'input': prompt1}) # input calling/invoke
#     print("Response time:", time.process_time()-start)
#     st.write(response['answer']) # input response
    
#     # with a streamlit expander
#     with st.expander("Document similarity search"):
#         # find the relevant chunks
#         for i, doc in enumerate(response["context"]):
#             st.write(doc.page_content)
#             st.write("------------------")

import streamlit as st
import os
import time
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

# NEW (compatible import)
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

# API KEY
groq_api_key = os.getenv("GROQ_API_KEY")

# LLM
llm = ChatGroq(
    groq_api_key=groq_api_key,
    model_name="llama3-8b-8192"
)

# Prompt
prompt = ChatPromptTemplate.from_template("""
Answer the question based only on the provided context.
<context>
{context}
</context>
Question: {input}
""")

st.title("Q&A Chatbot 🔥")

# 🔰 VECTOR STORE FUNCTION
def create_vector_store():
    if "vectors" not in st.session_state:
        embeddings = OllamaEmbeddings(model="nomic-embed-text")

        loader = PyPDFDirectoryLoader("./Pdf_folder")
        docs = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100
        )
        final_docs = splitter.split_documents(docs)

        st.session_state.vectors = FAISS.from_documents(final_docs, embeddings)

# Input
user_question = st.text_input("Ask question from your PDFs")

# Button
if st.button("Create Vector DB"):
    create_vector_store()
    st.success("Vector DB Ready ✅")

# 🔰 MAIN LOGIC (LCEL WAY)
if user_question and "vectors" in st.session_state:

    retriever = st.session_state.vectors.as_retriever()

    # LCEL Chain (NEW METHOD ✅)
    chain = (
        {
            "context": retriever,
            "input": RunnablePassthrough()
        }
        | prompt
        | llm
    )

    start = time.process_time()
    response = chain.invoke(user_question)

    st.write(response.content)
    st.write("Response time:", time.process_time() - start)

    # Debug
    with st.expander("Retrieved Documents"):
        docs = retriever.get_relevant_documents(user_question)
        for doc in docs:
            st.write(doc.page_content)
            st.write("------")