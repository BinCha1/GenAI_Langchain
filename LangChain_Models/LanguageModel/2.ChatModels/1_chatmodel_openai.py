from langchain_openai import ChatOpenAI
from dotenv import load_dotenv


load_dotenv()

## during creating object we can pass other parameter too
## temperature(0-2):Creativityparameter , katiko creativity chaiya xa answer response
## lower: asnwer deterministic
## higher(7-9): random, creative and diverse

## max_completion_token= output ma katiko tokens chaiya xa
## response ma maximum 10 ota tokens matra hunxa output ma
model=ChatOpenAI(model='gpt-4',temperature=1.5, max_completion_tokens=10)

result=model.invoke("What is the capital of India")

print(result.content)
## if we want to see only the asnwer instead of all explanation we do (result.content)
## content =which is actually answer