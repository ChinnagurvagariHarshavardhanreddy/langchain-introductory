from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.tools import tool
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import requests
from bs4 import BeautifulSoup

load_dotenv()

model = ChatGroq(model='groq/compound-mini', temperature=0)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an analyst. Use the provided tools to answer questions."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

@tool
def browse_website(url: str) -> str:
    """Fetch a webpage and return its visible text content."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.extract()
        
        text = soup.get_text(separator=' ', strip=True)
        # Limit to first 3000 characters to avoid huge outputs
        return text[:3000] if len(text) > 3000 else text
    except Exception as e:
        return f"Error fetching {url}: {str(e)}"

agent = create_tool_calling_agent(model=model, tools=[browse_website], prompt=prompt)
executor = AgentExecutor(agent=agent, tools=[browse_website], verbose=True)

result = executor.invoke({"input": "tell me what is fable 5 ?"})

print(result)