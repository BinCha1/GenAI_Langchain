from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv


load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-1.5-flash')

## input send grna llm lai yo sab leykhna
messages=[
    SystemMessage(content='you are a helpful assistant'),
    HumanMessage(content='Tell me about langchain')
]


## teslai model ko pass pathayeym ra model ley diyeyko response  result ma rakhem 
result=model.invoke(messages)


#3 result yesbata ayeykko result ko content lai extract gareyra tesbata AI MEssage garauni

messages.append(AIMessage(content=result.content))

print(messages)