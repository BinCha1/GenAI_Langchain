##  help extract strctured json data from llm response based on predefined field schemas

from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv
import os
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="Google/gemma-2-2b-it",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")
)

model = ChatHuggingFace(llm=llm)

##schema enforces the output to be in a specific format
schema=[
    ResponseSchema(name='fact-1', description='fact1 about the topic'),
    ResponseSchema(name='fact-2', description='fact2 about the topic'),
    ResponseSchema(name='fact-3', description='fact3 about the topic'),

]

parser=StructuredOutputParser.from_response_schemas(schema)

## now model parser  is ready now prompt ready

template=PromptTemplate(
    template='Give 3 fact about the {topic} \n {format_instruction} ',
    input_variables=['topic'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)


## 
prompt=template.invoke({'topic':'Black Holes'})
result=model.invoke(prompt)
final_result=parser.parse(result.content)
print(final_result)
# instead of writing the above three line we can use chain
# chain basically a pipeline of operations of llm model
# we can use the pipe operator | to connect the operations






# by using chain 
chain=template | model | parser
result=chain.invoke({'topic':'Black Holes'})
print(result)  # This will print the structured output as a dictionary


## disadvantage of structured output parser
#1. cant do data validation
