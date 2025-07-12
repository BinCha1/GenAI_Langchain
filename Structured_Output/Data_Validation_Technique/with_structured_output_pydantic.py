from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated,Optional, Literal
from pydantic import BaseModel, Field 


load_dotenv()

class Review(BaseModel):
    key_theme:list[str]=Field(description='write down all the key themmes discussed in the review in a list')
    summary:str=Field(description='A brief summary of the review')
    sentiment:Literal['pos','neg']=Field(description='Return sentiment of the review either negative, positive or neutral')
    pros:Optional[list[str]]=Field(default=None,description='Write down all the pros inside a list')
    cons:Optional[list[str]]=Field(default=None, description='write down all the cons inside a list')
    name:Optional[str]=Field(default=None, description='write down the name of the reviewer')




model=ChatGoogleGenerativeAI(model="gemini-1.5-flash")



strctured_model=model.with_structured_output(Review)

result=strctured_model.invoke("""Please extract the key themes, provide a summary, identify sentiment, and list pros and cons from the following customer review. Also mention the reviewer's name if available.

Review: Service was great, prompt and efficient. My Silver Skillet meal was filling, hot and tasty, Omelet was delicious and potato pancakes are the best review by binisha chapagain.
""")

#pydantic object ma so dont this way
print(result.name)

#print(result['sentiment'])
