import streamlit as st
import requests

def get_response_openai(input_text):
    response = requests.post("http://localhost:8001/essay/invoke",
    json = {"input":{"topic":input_text}})

    return response.json()["output"]["content"]


def get_response_ollama(input_text):
    response = requests.post("http://localhost:8001/poem/invoke",
    json = {
        "input":{
            "topic":input_text
        }
    })

    return response.json()["output"]["content"]

# use of steamlit for making frontend UI

st.title("Langchian web-app aplication chatbot")

input_text1 = st.text_input("write an eassy of 200 words")
input_text2 = st.text_input("write an poem of 200 words")

if input_text1:
    st.write(get_response_openai(input_text1))

if input_text2:
    st.write(get_response_ollama(input_text2))    