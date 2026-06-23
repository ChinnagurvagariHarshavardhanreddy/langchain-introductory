from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
load_dotenv()

# model = ChatGroq(model="openai/gpt-oss-120b",temperature=0)
res=PromptTemplate.from_template("Hello {name}")
prompt=res.invoke({
    "name" : "Harsha"
})
print(prompt.text)
