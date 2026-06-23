from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

prompt = PromptTemplate.from_template('''topic : Explain {topic} in this adult
                                      Return this topic as JSON
                                      {{
                                      "explanation" : explain here is topic,
                                      "sentiment" : "positive"/"neutral"/"negative"
                                      }}
                                      ''')

model = ChatGroq( model= "groq/compound-mini" , temperature=0)

parser = JsonOutputParser()

chain = prompt | model | parser

result =  chain.invoke({
    'topic' : 'terrarrism'
})

print(result)
print(result['explanation'])
print('*****************************************************')
print(result['sentiment'])