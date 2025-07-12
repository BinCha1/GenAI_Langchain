from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv
import os
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="Google/gemma-2-2b-it",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")
)

model = ChatHuggingFace(llm=llm)




parser=JsonOutputParser()





template=PromptTemplate(
   # template="give me the name , age and city of the fiction person\n {format_instructions}",
   #input_variable=[]
    template="Give me 5 facts about {topic} \n {format_instructions}",
    input_variables=["topic"],
    partial_variables={
        'format_instructions':parser.get_format_instructions()
    }
)


#prompt=template.format()
#result=model.invoke(prompt)
#final_result=parser.parse(result.content)



## instesad of writing the above three line w can use chain
chain=template | model | parser

result=chain.invoke({})


print(result)  # This will print the structured output as a dictionary




# json output parse disadvantage 
#1. it doesnotenforce  schema