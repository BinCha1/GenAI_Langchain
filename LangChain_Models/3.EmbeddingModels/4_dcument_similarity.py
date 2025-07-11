from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

#3embedding model created
embedding=OpenAIEmbeddings(model='text-embedding-3-large',dimensions=32)

documents = [
    "Delhi is the capital of India",
    "Kolkata is the capital of West Bengal",
    "Paris is the capital of France",
    "Tokyo is the capital of Japan",
    "Canberra is the capital of Australia"
]

query='tell me about canberra'

doc_embedding=embedding.embed_documents(documents)
query_embedding=embedding.embed_query(query)


## red vector(query) ra doc ko similarity nikalna ko lagi used 
print(cosine_similarity([query_embedding],doc_embedding))