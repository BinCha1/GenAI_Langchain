from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
import streamlit as st
import os

#3load env
load_dotenv()

## is is static prompt
 
llm=HuggingFaceEndpoint(
## to tell which model want to used from wide range of model
    repo_id="HuggingFaceH4/zephyr-7b-beta",
## secondly, tell the model what task you want to performed 
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN"),
    max_new_tokens=50,
    temperature=0.2
)
      
model=ChatHuggingFace(llm=llm)



# making  a simplw ui
st.header('Research tool')

user_input=st.text_input('Enter your prompt')

if st.button('Summarize'):
    result=model.invoke(user_input)
    st.write(result.content)
 
