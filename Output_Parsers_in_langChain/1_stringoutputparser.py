from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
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

## 3rd prompt (string output parser)
parser = StrOutputParser()

# now i have my model, template and parser ready we can create a chain
## chain basically a pipeline of operations of llm model 
chain=template1 | model |  parser | template2 | model | parser

result=chain.invoke({"topic":"Black Holes"})

print(result)  # This will print the final summary of the detailed report on Black Holes