## for this we have import chatpromt teplatte


## this is how we create a dynaic set of message


from langchain_core.prompts import ChatPromptTemplate
#from langchain_core.messages import SystemMessage, HumanMessage


chat_template=ChatPromptTemplate([
    ('system','You are a helpful {domain} expert'),
    ('human','Explain in simple term, what is {topic}')


   ## SystemMessage(content='You are a helpful {domain} expert'),

    ##HumanMessage(content='Explain in simple term, what is {topic}')
])

prompt=chat_template.invoke({
    'domain':'cricket',
    'topic':'Dusra'
})

print(prompt)

## prompt template= single term message
##chat promt template=multi tuen conversation, yesma placeholder fit grna ko lagi used chatpromttemplate