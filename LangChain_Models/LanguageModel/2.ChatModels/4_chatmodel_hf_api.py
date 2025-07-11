## HuggingFaceEndpoint = used when we want to used hugginh face api key
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os;

load_dotenv()

llm=HuggingFaceEndpoint(
## to tell which model want to used from wide range of model
    repo_id="HuggingFaceH4/zephyr-7b-beta",
## secondly, tell the model what task you want to performed 
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")
      
)

model=ChatHuggingFace(llm=llm)

result=model.invoke("Wnat is the capital of india")

print(result.content)

