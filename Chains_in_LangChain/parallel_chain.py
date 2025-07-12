## overview parallel  chain
## we create an interesting applicastin
# where user provide a text(any specific topics detailed explained, let say linearregression were its deeply discuss),
##generate two things:1)Notes 2) Quiz 
## both combined and send to user

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_huggingface import ChatHuggingFace
from langchain_huggingface.llms import HuggingFaceEndpoint
from langchain_core.runnables import RunnableParallel
import os

##Runnableparallel allow to run multiple chain parallel

load_dotenv()

model1=ChatGoogleGenerativeAI(model="gemini-1.5-flash")

llm=HuggingFaceEndpoint(repo_id="HuggingFaceH4/zephyr-7b-beta",
                        huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")
                        )

model2=ChatHuggingFace(llm=llm)

# first prompt
prompt1=PromptTemplate(
    template="Generate short and simple notes for the follwwing text\n {text}",
    input_variables=['text']
)

#second prompt
prompt2=PromptTemplate(
    template="Generates 5 short question answer from the following text\n{text}",
    input_variables=['text']
)

## prompt 3 ( where we combined both output)
prompt3=PromptTemplate(
    template="Merge the provided notes and quiz into a single document \n notes-> {notes} and quiz->{quiz}",
    input_variables=['notes','quiz']
)


##
parser=StrOutputParser()


##parallel part of chain
parallel_chain=RunnableParallel({
    'notes':prompt1|model1|parser,
    'quiz':prompt2|model2|parser

}
)

##merge chain
merge_chain=prompt3|model1|parser


## final chain=parallel chain + merge chain
final_chain=parallel_chain|merge_chain

text = """
Linear regression is a fundamental statistical method used to model the relationship between a dependent variable and one or more independent variables. It assumes a linear relationship, meaning that the change in the dependent variable is proportional to the change in the independent variable(s). The simplest form, simple linear regression, involves one independent variable and fits a straight line to the data points using the least squares method. This line, called the regression line, is used to predict values and understand trends. Linear regression is widely used in fields such as economics, biology, and engineering for tasks like forecasting, risk assessment, and data analysis. Key concepts include the slope and intercept of the regression line, residuals (differences between observed and predicted values), and the coefficient of determination (R-squared), which measures how well the model explains the variability of the data."""

result=final_chain.invoke({'text':text})

print(result)

final_chain.get_graph().print_ascii()