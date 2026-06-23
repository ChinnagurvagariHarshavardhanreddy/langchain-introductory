from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv()

chat = PromptTemplate.from_template("Hello my name is {name} , i am studying in {college}")

prompt = chat.invoke({
    "name" : "Harsha",
    "college" : "AITS"
})
print(prompt.text)