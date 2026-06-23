from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough , RunnableParallel
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model= 'groq/compound-mini' , temperature=0)

parser = StrOutputParser()

prompt = PromptTemplate.from_template("explain {topic}")

explain_chain = prompt | model | parser

chain = RunnableParallel({
    'topic' : RunnablePassthrough(),
    'explain' : explain_chain
})
result = chain.invoke({'topic' : 'langgraph'})
print(result['topic'])
print('***********************************************************************************************************')
print(result['explain'])