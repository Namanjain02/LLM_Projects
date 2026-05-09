from fastapi import FastAPI
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
# from langchain_community.llms import Ollama
from langserve import add_routes
import os
import uvicorn
from dotenv import load_dotenv
from langchain_ollama import OllamaLLM


# load .env file

load_dotenv()

# define environment

os.environ['OPENAI_API_KEY'] = os.getenv('OPENAI_API_KEY')

# create fastapi app

app = FastAPI(
    title = " Langchain Server API Testing",
    version = "1.0",
    descriptions = "A simple api server"
)

# model define

model = ChatOpenAI()

llm = OllamaLLM(model="llama2")

# mistral_llm = Ollama(model="mistral")


# adding openai routes

add_routes(
    app,
    model,
    path="/openai"
)

add_routes(
    app,
    llm,
    path="/llm"
)

# add_routes(
#     app,
#     mistral_llm,
#     path="/mistral"
# )

# prompt
prompt1 = ChatPromptTemplate.from_template("write an essay on {topic} around 200 words")

prompt2 = ChatPromptTemplate.from_template("write an poem on {topic} around 200 words")

# prompt 
# prompt1 = ChatPromptTemplate.from_messages([
#     ("system", "You are an expert essay writer."),
#     ("user", "Write an essay on {topic} around 200 words")
# ])

# prompt2 = ChatPromptTemplate.from_messages([
#     ("system", "You write simple poems."),
#     ("user", "Write a poem on {topic} around 200 words")
# ])

# add routes

add_routes(
    app,
    prompt1|model,
    path = "/essay"
)

add_routes(
    app,
    prompt2|llm,
    path = "/poem"  
)

# run server
if __name__=="__main__":
    uvicorn.run(app,host="localhost",port=8001)