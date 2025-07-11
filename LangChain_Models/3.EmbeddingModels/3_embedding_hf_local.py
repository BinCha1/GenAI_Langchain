## embedding using open source from huggingface
from langchain_huggingface import HuggingFaceEmbeddings

embedding=HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

text='kathmandu os the capital city of Nepal'

## we can also embedded multiple document 

vector=embedding.embed_query(text)

print(str(vector))