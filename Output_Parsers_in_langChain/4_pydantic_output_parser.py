## Pydantic Output Parser
# Pydantic is a data validation and data parsing library for Python.
# It ensures that the data you work with is correct, structured, and type-safe.
## schema formed grda pydantic ko object ma convert garna sakinchha 
## schme enforce and validate the output to be in a specific format

##why use pydantic output parser?
#1. strict schema enforcement: Pydantic allows you to define a schema for your output data, ensuring that it adheres to the specified structure and data types. This helps catch errors early and provides clear expectations for the output format.
#2. data validation: Pydantic automatically validates the output data against the defined schema, ensuring that it meets the specified constraints and requirements. This helps maintain data integrity and consistency.
#3. type safety: Pydantic provides strong typing for your output data, allowing you to work with structured data confidently. It helps catch type-related errors at runtime, reducing the risk of bugs and improving code reliability.
#4. seamless integration: Pydantic integrates well with various frameworks and libraries, making it easy to use in your existing codebase. It provides a familiar interface for defining and validating data structures.


from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv
import os
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field


load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="Google/gemma-2-2b-it",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")
)

model = ChatHuggingFace(llm=llm)

## pydantic object which defines the schema for the output
class Person(BaseModel):
    name: str = Field( description="The name of the person")
    age: int = Field( description="The age of the person", gt=18)
    city: str = Field( description="The city where the person lives")
    occupation: str = Field( description="The occupation of the person")


##parser is used to parse the output from the model into a Pydantic object
parser = PydanticOutputParser(pydantic_object=Person)

## template is used to format the input to the model
template = PromptTemplate(
    template="generate the name, age, city, and occupation of a {place} \n {format_instructions}",
    input_variables=["place"],
    partial_variables={
        'format_instructions': parser.get_format_instructions()
    }
)   


## 
#3we create prompt using the template 
prompt = template.invoke({'place': 'india'})
#4 we invoke the model with the prompt and parse the output using the parser
result = model.invoke(prompt)
#5 finally, we parse the result into a Pydantic object
final_result = parser.parse(result.content)
print(final_result)  # This will print the structured output as a Pydantic object
## instead of writing the above three line we can use chain




## using chain 
chain = template | model | parser
result = chain.invoke({'place': 'india'})
print(result)  # This will print the structured output as a Pydantic object





