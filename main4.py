from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

prompt = PromptTemplate.from_template("Explain {topic} in this adult")

model = ChatGroq( model= "groq/compound-mini" , temperature=0)

parser = StrOutputParser()

chain = prompt | model | parser

result =  chain.invoke({
    'topic' : 'Sex'
})

print(result)