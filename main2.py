from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model="groq/compound-mini",temperature=0)

text = model.invoke("what isn antropic")

print(text.content)