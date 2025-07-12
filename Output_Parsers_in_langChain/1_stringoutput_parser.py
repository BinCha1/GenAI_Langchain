from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os

load_dotenv()  # Loads environment variables from .env file

model=ChatGoogleGenerativeAI(model="gemini-1.5-flash")

##1st prompt(detailed report)
template1=PromptTemplate(
    input_variables=["topic"],
    template="write a detailed report on {topic}"
)



## 2nd prompt(summary)
template2=PromptTemplate(
    input_variables=["text"],
    template="write a summary on {text}"
)


## fisrt senf template 1 into llm model
prompt1=template1.invoke({"topic":"Black Holes"})

result=model.invoke(prompt1)

## then send the result of template 1 into template 2
prompt2=template2.invoke({"text":result.content})
result1=model.invoke(prompt2)

print(result1.content)