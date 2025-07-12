## user give feeback on some product , analysis feedback and sentiment(pos/neg)
## if sentiment pos= thankyou for kind work as reply
## if neg= sorry for inconventice and resolve it soon as a reply

## how chain works:
## 1. User provides feedback on a product.
## 2. The feedback is sent to a language model for analysis.
## 3. The model extracts the sentiment (positive or negative).
## 4. If the sentiment is positive, reply with "Thank you for your kind words."
## 5. If the sentiment is negative, reply with "Sorry for the inconvenience, we will resolve it soon."

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_huggingface.llms import HuggingFaceEndpoint
from langchain_core.runnables import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal
import os

# Load environment variables
load_dotenv()

# Set up model
model = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

# Parser for plain text output
parser = StrOutputParser()

# Schema to classify feedback
class Feedback(BaseModel):
    sentiment: Literal['positive', 'negative'] = Field(description="The sentiment of the feedback, either positive or negative")

parser2 = PydanticOutputParser(pydantic_object=Feedback)

# Prompt to classify feedback sentiment
prompt1 = PromptTemplate(
    template="Classify the sentiment of the following feedback into 'positive' or 'negative'.\nFeedback: {feedback}\n{format_instructions}",
    input_variables=['feedback'],
    partial_variables={'format_instructions': parser2.get_format_instructions()}
)

# Classifier chain
classifier_chain = prompt1 | model | parser2

# Prompt for positive response
prompt2 = PromptTemplate(
    template="Write an appropriate response for the positive feedback:\n{feedback}",
    input_variables=['feedback']
)

# Prompt for negative response
prompt3 = PromptTemplate(
    template="Write an appropriate response for the negative feedback:\n{feedback}",
    input_variables=['feedback']
)

# Branch chain based on sentiment value
branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive", prompt2 | model | parser),
    (lambda x: x.sentiment == "negative", prompt3 | model | parser),
    RunnableLambda(lambda x: "No valid sentiment found.")
)

# Final chain: sentiment classification -> conditional response
final_chain = classifier_chain | branch_chain

# Test feedback input
result = final_chain.invoke({'feedback': 'I love the product, it is amazing!'})

print(result)
# This will print the response based on the sentiment of the feedback