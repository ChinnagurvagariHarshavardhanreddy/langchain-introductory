from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv

load_dotenv()

model=ChatGroq(model='groq/compound-mini' , temperature=0)

parser = StrOutputParser()

prompt1 = PromptTemplate.from_template('Explain what is {topic}')

prompt2 = PromptTemplate.from_template('make a Visualize based on {topic}')

prompt3 = PromptTemplate.from_template('Application of this {topic} and how we using it ')

explain_chain = prompt1 | model | parser

vizualize_chain =  prompt2 | model | parser

appication_chain = prompt3 | model | parser

output = RunnableParallel({
    'explain' : explain_chain ,
    'vizualize' : vizualize_chain ,
    'application' : appication_chain
})

result = output.invoke({'topic' : 'HTML'})

print(result['explain'])
print('***********************************************************')
print(result['vizualize'])
print('***********************************************************')
print(result['application'])