
#A message Placeholder in Langchain is a special placeholder used inside a 
#chatprompttemplate to dynamically insert chat history or a list of messages at runtimes


from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder


#chat template
chat_template=ChatPromptTemplate([
    ('system','You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])


chat_history=[]

## load chat history
with open('chat_history.txt') as f:
   chat_history.extend( f.readlines())

print(chat_history)

## CREATE PROMPT 
prompt=chat_template.invoke({
   'chat_history':chat_history,
   'query':'ehere is my refund'
})

print(prompt)