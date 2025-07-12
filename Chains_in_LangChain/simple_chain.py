from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()



prompt = PromptTemplate(
    template="Generates 5 interesting facts about {country}",
    input_variables=["country"]
)   

# Initialize the Google Generative AI model
model = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

parser= StrOutputParser()

## We create a chain that combines the prompt, model, and parser
## | this is the pipe operator which is used to combine the components
# This chain will first format the input using the prompt, then invoke the model, and finally parse the output
chain = prompt | model | parser

# Invoke the chain with the input
result = chain.invoke({"country": "Nepal"})

print(result)  # This will print the structured output as a string

chain.get_graph().print_ascii()  # This will print the graph of the chain