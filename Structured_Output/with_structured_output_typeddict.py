from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated,Optional


load_dotenv()

## schema
class Review(TypedDict):
## llm lai guide grna sakinxa so that it undersatnd what actually to do (Annotated gareyra)
    key_theme:Annotated[list[str],'Write down all the key themes discussed in the review in a list']
    summary:Annotated[str,'A brief summary of the review']
    sentiment:Annotated[str,'Return sentiment of the review either negative, positive or neutral']
    pros:Annotated[Optional[list[str]],'write down all the pros inside a list']
    cons:Annotated[Optional[list[str]],'write down all the cons inside a list']
    name:Annotated[Optional[str],'write the name of the reviewer']

model=ChatGoogleGenerativeAI(model="gemini-1.5-flash")



strctured_model=model.with_structured_output(Review)

result=strctured_model.invoke("""Please extract the key themes, provide a summary, identify sentiment, and list pros and cons from the following customer review. Also mention the reviewer's name if available.

Review: Service was great, prompt and efficient. My Silver Skillet meal was filling, hot and tasty, Omelet was delicious and potato pancakes are the best review by binisha chapagain.
""")

#print(result)
print(result['name'])

#print(result['sentiment'])
