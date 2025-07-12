## over view( topic=> llm=> report=>llm=>summarize)

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

## PROMT 1
prompt1 = PromptTemplate(
    template="Generate a detailed report on the topic: {topic}",
    input_variables=["topic"]
)

## PROMPT 2
prompt2 = PromptTemplate(
    template="Summarize the following report: {report}",
    input_variables=["report"]
)
## Initialize the Google Generative AI model
model = ChatGoogleGenerativeAI(model="gemini-1.5-flash")


## PARSER
parser=StrOutputParser()

## chain begin with prompt 1
chain=prompt1|model|parser|prompt2|model|parser

#3 invoke the chain now
result=chain.invoke({'topic':'unemployement in Nepal'})

print(result)

#3 to check how thw check workflow
chain.get_graph().print_ascii()