# import streamlit as st
# import os
# import tempfile

# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_community.document_loaders import PyPDFLoader

# # from langchain_text_splitters import RecursiveCharacterTextSplitter
# # from langchain_ollama import OllamaEmbeddings
# # from langchain_community.vectorstores import FAISS

# # Api setup
# from dotenv import load_dotenv
# load_dotenv()

# groq_api_key=os.getenv("GROQ_API_KEY")

# # create llm
# llm = ChatGroq(
#     model_name = "llama3-8b-8192"
#     groq_api_key = groq_api_key
# )

# st.title("Resume Analyzer AI Chatbot")
# st.write("upload you resume here")

# file = st.file_uploader("your pdf",type=["pdf"])

# # Resume Analysis Prompt
# resume_prompt = ChatPromptTemplate.from_documents("""
# You are an expert HR and ATS (Applicant Tracking System).

# Analyze the resume and provide:

# 1. Resume Score (out of 100)
# 2. ATS Score (out of 100)
# 3. Key Strengths
# 4. Weaknesses
# 5. Missing Skills
# 6. Improvement Suggestions

# Resume:
# {text}
# """)

# # job matching prompt

# job_prompt = ChatPromptTemplate.from_template("""
# You are an expert recruiter.

# Compare the resume with the job description.

# Provide:
# 1. Match Percentage
# 2. Missing Skills
# 3. Suggestions to improve match

# Resume:
# {resume}

# Job Description:
# {job}
# """)



# loader = PyPDFLoader("your pdf")
# docs = loader.load()

# splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=100)
# final_documents = splitter.split_documents

# embeddings = OllamaEmbeddings()

# vector =  FAISS.from_documents(final_documents,embeddings)


import streamlit as st
import os
import tempfile
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader


# =========================
# 🔐 Load API Key
# =========================
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

# =========================
# 🤖 LLM (FIXED MODEL ✅)
# =========================
llm = ChatGroq(
    groq_api_key=groq_api_key,
    model="llama-3.1-8b-instant"   # ✅ UPDATED MODEL
)

# =========================
# 🎨 UI Setup
# =========================
st.set_page_config(page_title="Resume Analyzer AI", layout="wide")
st.title("📊 Resume Analyzer AI")
st.write("Upload your resume and get AI-powered insights 🚀")

# =========================
# 📂 Upload
# =========================
uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

# =========================
# 📌 Safe PDF Extractor (FIXED)
# =========================
def extract_text(uploaded_file):
    if uploaded_file is None:
        st.warning("⚠️ Please upload a file first")
        return None

    uploaded_file.seek(0)  # 🔥 reset pointer

    file_bytes = uploaded_file.read()

    # ❌ empty file check
    if not file_bytes:
        st.error("❌ Uploaded file is empty. Please upload a valid PDF.")
        return None

    # Save temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(file_bytes)
        file_path = tmp.name

    try:
        loader = PyPDFLoader(file_path)
        docs = loader.load()

        if not docs:
            st.error("❌ No content found in PDF.")
            return None

        text = "\n".join([doc.page_content for doc in docs])
        return text

    except Exception as e:
        st.error(f"❌ Error reading PDF: {e}")
        return None


# =========================
# 🧠 Prompts
# =========================
analysis_prompt = ChatPromptTemplate.from_template("""
You are an expert HR and ATS system.

Analyze the resume and provide:

1. Resume Score (out of 100)
2. ATS Score (out of 100)
3. Key Strengths
4. Weaknesses
5. Missing Skills
6. Improvement Suggestions

Resume:
{text}
""")

job_prompt = ChatPromptTemplate.from_template("""
You are an expert recruiter.

Compare the resume with the job description.

Provide:
1. Match Percentage
2. Missing Skills
3. Suggestions to improve match

Resume:
{resume}

Job Description:
{job}
""")

# =========================
# 📊 Tabs
# =========================
tab1, tab2 = st.tabs(["📄 Resume Analysis", "🎯 Job Matching"])

# =========================
# 📄 Resume Analysis
# =========================
with tab1:
    if uploaded_file:
        st.write(f"📁 File size: {uploaded_file.size} bytes")

        resume_text = extract_text(uploaded_file)

        if resume_text:
            st.success("✅ Resume processed successfully")

            if st.button("Analyze Resume"):
                with st.spinner("Analyzing... ⏳"):
                    try:
                        chain = analysis_prompt | llm
                        response = chain.invoke({"text": resume_text})

                        st.subheader("📊 Analysis Result")
                        st.write(response.content)

                    except Exception as e:
                        st.error(f"❌ LLM Error: {e}")

# =========================
# 🎯 Job Matching
# =========================
with tab2:
    job_desc = st.text_area("Paste Job Description")

    if uploaded_file and job_desc:
        resume_text = extract_text(uploaded_file)

        if resume_text:
            if st.button("Match Job"):
                with st.spinner("Matching... ⏳"):
                    try:
                        chain = job_prompt | llm
                        result = chain.invoke({
                            "resume": resume_text,
                            "job": job_desc
                        })

                        st.subheader("🎯 Match Result")
                        st.write(result.content)

                    except Exception as e:
                        st.error(f"❌ Error: {e}")