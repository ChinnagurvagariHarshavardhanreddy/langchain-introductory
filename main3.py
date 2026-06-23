from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.messages import SystemMessage
from dotenv import load_dotenv

load_dotenv()

# chat = PromptTemplate.from_template([
#                                     ('system','act like teacher'),
#                                     ('human','my name is {name}')])
# prompt=chat.invoke({
#     'name' : 'Harsha'
# })
chat = ChatPromptTemplate.from_messages([
    ('system','act like you are my girlfriend'),
    MessagesPlaceholder(variable_name='place'),
    ('human','hello i {emotion} you , where you want to go')
])
place = [
    SystemMessage(content=" we want to go temple room also you are angry now")
]
prompt = chat.invoke({
    'place' : place,
    "emotion" : "love"
})
model = ChatGroq(model='groq/compound-mini',temperature=0)
txt = model.invoke(prompt)
print(txt.content)