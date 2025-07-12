from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated,Optional, Literal
from pydantic import BaseModel, Field 


load_dotenv()

## create a json schema
json_schema = {
    "title": "Student",
    "description": "schema about student",
    "type": "object",
    "properties": {
        "key_theme": {
            "type": "array",
            "items": {
                "type": "string"
            },
    }, 
        "summary": {
            "type": "string"
        },
        "sentiment": {
            "type": "string",
            "enum": ["pos", "neg"]
        },
        "pros": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "nullable": True
        },
        "cons": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "nullable": True
        },
        "name": {
            "type": ["string", "null"]
        }
},
    "required": ["key_theme", "summary", "sentiment"]
  
}

model=ChatGoogleGenerativeAI(model="gemini-1.5-flash")



strctured_model=model.with_structured_output(json_schema)

result=strctured_model.invoke("""Please extract the key themes, provide a summary, identify sentiment, and list pros and cons from the following customer review. Also mention the reviewer's name if available.

Review: Service was great, prompt and efficient. My Silver Skillet meal was filling, hot and tasty, Omelet was delicious and potato pancakes are the best review by binisha chapagain.
""")

#pydantic object ma so dont this way
print(result['name'])

#print(result['sentiment'])
