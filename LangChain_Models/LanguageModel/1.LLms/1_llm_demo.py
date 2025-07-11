from langchain_openai import OpenAI
from dotenv import load_dotenv

## load the open ai key , here get open ai key
load_dotenv()

## Main work start Noww


## openai object create , model="which model which we want Version"
llm=OpenAI(model='gpt-3.5-turbo-instruct')


## with object help call invoke function , with invoke we comunicate with this model gpt

## behind it , invoke hit the model and get the reply as per argument str
result=llm.invoke("What is the capital of Nepal")

print(result)



## short note; LLm take string as input and generate string as Output