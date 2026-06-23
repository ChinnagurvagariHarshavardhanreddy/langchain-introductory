# 🦜🔗 LangChain with Groq — Complete Guide

> Based on the YouTube tutorial: [LangChain Full Course](https://www.youtube.com/watch?v=dtZrY-AhEyA&t=3293s) & [Official LangChain Docs](https://docs.langchain.com/oss/python/langchain/quickstart)

---

## 📋 Table of Contents

1. [What is LangChain?](#what-is-langchain)
2. [What is Groq?](#what-is-groq)
3. [Installation & Setup](#installation--setup)
4. [Basic Prompt Templates](#basic-prompt-templates)
5. [Chat Prompt Templates](#chat-prompt-templates)
6. [Using Chat Models](#using-chat-models)
7. [MessagesPlaceholder & System Messages](#messagesplaceholder--system-messages)
8. [Building a Basic Agent](#building-a-basic-agent)
9. [Tools & Function Calling](#tools--function-calling)
10. [Adding Memory (Conversation History)](#adding-memory-conversation-history)
11. [Tracing with LangSmith](#tracing-with-langsmith)
12. [Best Practices & Tips](#best-practices--tips)
13. [Project Structure](#project-structure)

---

## What is LangChain?

LangChain is a powerful framework for building applications powered by Large Language Models (LLMs). It provides:

- **Prompt Templates** — Reusable, dynamic prompts
- **Chat Models** — Interface to LLMs (OpenAI, Groq, Anthropic, etc.)
- **Tools** — Let models interact with external systems
- **Agents** — Reasoning loops that use tools to accomplish tasks
- **Memory** — Persist conversation context across interactions

---

## What is Groq?

Groq is a high-speed LLM inference platform that provides **extremely fast** responses using their custom LPU (Language Processing Unit) hardware. It supports models like:

| Model | ID |
|---|---|
| Llama 3.3 70B | `llama-3.3-70b-versatile` |
| Mixtral 8x7B | `mixtral-8x7b-32768` |
| Gemma 2 9B | `gemma2-9b-it` |
| Compound Mini | `groq/compound-mini` |

---

## Installation & Setup

### Step 1: Install Dependencies

```bash
pip install langchain langchain-core langchain-groq python-dotenv
```

### Step 2: Get a Groq API Key

1. Go to [console.groq.com](https://console.groq.com)
2. Sign up / Log in
3. Navigate to **API Keys** → Create a new key
4. Copy the key

### Step 3: Set Up Environment Variables

Create a `.env` file in your project root:

```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

> ⚠️ **Never commit your `.env` file to Git!** Add it to `.gitignore`.

---

## Basic Prompt Templates

Prompt templates let you create reusable prompts with dynamic variables.

### Simple Prompt Template (`main.py`)

```python
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

# Create a prompt template
template = PromptTemplate.from_template("Hello {name}")

# Invoke with variables
prompt = template.invoke({
    "name": "Harsha"
})

print(prompt.text)
# Output: Hello Harsha
```

### Multiple Variables (`main1.py`)

```python
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

# Template with multiple variables
chat = PromptTemplate.from_template("Hello my name is {name}, i am studying in {college}")

prompt = chat.invoke({
    "name": "Harsha",
    "college": "AITS"
})

print(prompt.text)
# Output: Hello my name is Harsha, i am studying in AITS
```

### Using `|` Pipe Syntax (LangChain Expression Language)

```python
# You can also format using the pipe operator
prompt = PromptTemplate.from_template("Tell me a joke about {topic}")
chain = prompt | model  # Chains prompt output directly into the model
```

---

## Chat Prompt Templates

Chat models use **message-based** prompts instead of plain text. LangChain provides `ChatPromptTemplate` for this.

### Basic Chat Template

```python
from langchain_core.prompts import ChatPromptTemplate

# Define with tuples: (role, message)
chat = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant"),
    ("human", "Hello, my name is {name}")
])

# Invoke
prompt = chat.invoke({"name": "Harsha"})
print(prompt)
```

### Message Roles Explained

| Role | Purpose |
|---|---|
| `system` | Sets the AI's behavior/personality |
| `human` | Represents user input |
| `ai` | Represents model responses (used in few-shot examples) |

---

## Using Chat Models

### Connecting to Groq

```python
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Initialize the Groq model
model = ChatGroq(
    model="llama-3.3-70b-versatile",  # or any supported model
    temperature=0                       # 0 = deterministic, 1 = creative
)

# Simple invocation
response = model.invoke("What is the capital of France?")
print(response.content)
```

### Temperature Guide

| Temperature | Behavior | Use Case |
|---|---|---|
| `0` | Deterministic, factual | Code generation, Q&A |
| `0.3` | Mostly consistent | Summarization |
| `0.7` | Balanced | General chat |
| `1.0` | Creative, varied | Storytelling, brainstorming |

---

## MessagesPlaceholder & System Messages

For advanced chat templates that need dynamic message lists (e.g., conversation history), use `MessagesPlaceholder`.

```python
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import SystemMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# Create a chat template with a placeholder for message history
chat = ChatPromptTemplate.from_messages([
    ("system", "act like you are my girlfriend"),
    MessagesPlaceholder(variable_name='place'),   # Dynamic message list
    ("human", "hello i {emotion} you, where you want to go")
])

# Build a message list (conversation context)
place = [
    SystemMessage(content="we want to go temple room also you are angry now")
]

# Invoke the template
prompt = chat.invoke({
    'place': place,
    "emotion": "love"
})

# Send to model
model = ChatGroq(model='groq/compound-mini', temperature=0)
txt = model.invoke(prompt)
print(txt.content)
```

### Key Concepts

- **`MessagesPlaceholder(variable_name='place')`** — Injects a list of messages at runtime
- **`SystemMessage`** — System-level instructions injected into conversation
- This pattern is essential for **conversation memory** and **multi-turn chats**

---

## Building a Basic Agent

Agents are the core of LangChain. They reason, decide which tools to use, and iterate until the task is done.

```python
from langchain.agents import create_agent
from langchain_groq import ChatGroq

# Define a tool
def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

# Create the agent
agent = create_agent(
    model="groq:llama-3.3-70b-versatile",
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)

# Run the agent
result = agent.invoke(
    {"messages": [{"role": "user", "content": "What's the weather in San Francisco?"}]}
)
print(result["messages"][-1].content_blocks)
```

---

## Tools & Function Calling

Tools let your model interact with external systems — databases, APIs, file systems, etc.

### Creating Custom Tools

```python
from langchain.tools import tool
import urllib.request

@tool
def fetch_text_from_url(url: str) -> str:
    """Fetch the document from a URL."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; my-agent/1.0)"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        raw = resp.read()
    return raw.decode("utf-8", errors="replace")
```

### Tool Best Practices

- ✅ Always add a **docstring** — it becomes the tool's description for the model
- ✅ Use **descriptive parameter names**
- ✅ Return **clean, readable strings**
- ✅ Handle errors gracefully
- ❌ Don't make tools too broad — keep them focused

---

## Adding Memory (Conversation History)

Memory lets your agent remember past messages in a conversation.

```python
from langgraph.checkpoint.memory import InMemorySaver

# Create an in-memory checkpointer
checkpointer = InMemorySaver()

# Pass it to the agent
agent = create_agent(
    model=model,
    tools=[fetch_text_from_url],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=checkpointer,
)

# First message
result1 = agent.invoke(
    {"messages": [{"role": "user", "content": "My name is Alice"}]},
    config={"configurable": {"thread_id": "user-123"}},
)

# Second message — agent remembers the name!
result2 = agent.invoke(
    {"messages": [{"role": "user", "content": "What's my name?"}]},
    config={"configurable": {"thread_id": "user-123"}},
)
```

> 💡 In production, replace `InMemorySaver` with a persistent checkpointer (PostgreSQL, Redis, etc.)

---

## Tracing with LangSmith

LangSmith lets you **inspect, debug, and monitor** your agent's behavior.

### Setup

```bash
export LANGSMITH_TRACING="true"
export LANGSMITH_API_KEY="your-langsmith-api-key"
```

Then visit [smith.langchain.com](https://smith.langchain.com) to see traces of every LLM call, tool invocation, and agent step.

---

## Best Practices & Tips

| Tip | Details |
|---|---|
| **Use `.env` files** | Never hardcode API keys |
| **Set `temperature=0`** | For factual, deterministic outputs |
| **Write clear docstrings** | Tools and prompts are only as good as their descriptions |
| **Use `MessagesPlaceholder`** | For multi-turn conversations with history |
| **Enable tracing** | Use LangSmith to debug complex chains |
| **Use `create_agent`** | For most use cases — it handles tool calling automatically |
| **Use `create_deep_agent`** | When you need built-in planning, file system tools, and subagents |

---

## Project Structure

```
groq/
├── .env                  # API keys (DO NOT commit)
├── .gitignore            # Include .env here
├── main.py               # Basic prompt template example
├── main1.py              # Multiple variable prompt template
├── main3.py              # Chat template with MessagesPlaceholder
├── LANGCHAIN_GROQ_GUIDE.md  # This documentation
└── requirements.txt      # Dependencies
```

### Sample `requirements.txt`

```txt
langchain>=0.3.0
langchain-core>=0.3.0
langchain-groq>=0.2.0
python-dotenv>=1.0.0
```

---

## Quick Reference

```python
# ✅ Minimal setup to get started
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}")
])

chain = prompt | model
response = chain.invoke({"input": "Hello!"})
print(response.content)
```

---

## 📚 Resources

- [LangChain Official Docs](https://docs.langchain.com)
- [Groq Console](https://console.groq.com)
- [LangSmith](https://smith.langchain.com)
- [YouTube Tutorial](https://www.youtube.com/watch?v=dtZrY-AhEyA&t=3293s)
- [LangChain GitHub](https://github.com/langchain-ai/langchain)

---

*Generated for the LangChain + Groq workspace. Happy building! 🚀*
