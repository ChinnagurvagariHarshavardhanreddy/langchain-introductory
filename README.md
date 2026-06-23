# 🦜🔗 LangChain + Groq Explorations

A collection of examples and experiments demonstrating how to use **LangChain** with the **Groq API** for building LLM-powered applications — from basic prompt templates to autonomous agents with tool calling.

---

## 📖 Overview

This project walks through the fundamentals of LangChain integrated with Groq's ultra-fast LLM inference platform. Each Python file is a standalone example showcasing a specific LangChain concept, making it easy to learn and experiment step by step.

---

## 🗂 Project Structure

| File | Description |
|------|-------------|
| `main.py` | Basic prompt template with a single variable |
| `main1.py` | Prompt template with multiple variables |
| `main2.py` | Direct chat model invocation using `ChatGroq` |
| `main3.py` | Chat prompt templates with `SystemMessage` and `MessagesPlaceholder` |
| `main4.py` | LLM chain with JSON output parsing (`JsonOutputParser`) |
| `parallelemain.py` | Running multiple chains in parallel using `RunnableParallel` |
| `passmain.py` | `RunnablePassthrough` combined with `RunnableParallel` |
| `langchain.py` | LangChain agent with a web browsing tool |
| `langchain_agent.py` | Tool-calling agent using `AgentExecutor` with verbose output |
| `LANGCHAIN_GROQ_GUIDE.md` | Comprehensive guide covering all concepts in this repo |
| `*.md` (other) | AI-generated markdown content on various topics (Anthropic, Fable, HTML, etc.) |

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+**
- A **Groq API key** — get one at [console.groq.com](https://console.groq.com)

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/groq.git
   cd groq
   ```

2. **Install dependencies**

   ```bash
   pip install langchain langchain-groq python-dotenv requests beautifulsoup4
   ```

3. **Set up environment variables**

   Create a `.env` file in the project root:

   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

   > ⚠️ **Never commit your `.env` file to version control.**

4. **Run any example**

   ```bash
   python main.py
   ```

---

## 🧠 Concepts Covered

### Prompt Templates
Dynamic, reusable prompts with variable substitution:

```python
from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template("Explain {topic} in simple terms")
result = prompt.invoke({"topic": "LangChain"})
```

### Chat Models
Direct LLM invocation via the Groq API:

```python
from langchain_groq import ChatGroq

model = ChatGroq(model="groq/compound-mini", temperature=0)
response = model.invoke("What is LangChain?")
```

### Output Parsing
Structured output extraction from LLM responses:

```python
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
```

### LCEL Chains (LangChain Expression Language)
Compose pipelines with the pipe (`|`) operator:

```python
chain = prompt | model | parser
result = chain.invoke({"topic": "HTML"})
```

### Parallel Execution
Run multiple chains simultaneously with `RunnableParallel`:

```python
from langchain_core.runnables import RunnableParallel

parallel = RunnableParallel(
    explanation=explain_chain,
    visualization=viz_chain
)
```

### Agents & Tool Calling
Autonomous agents that reason and use external tools:

```python
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.tools import tool

@tool
def browse_website(url: str) -> str:
    """Fetch a webpage and return its visible text content."""
    ...
```

---

## 🔧 Models Used

| Model | ID | Notes |
|-------|----|-------|
| Compound Mini | `groq/compound-mini` | Default model used across examples |
| Llama 3.3 70B | `llama-3.3-70b-versatile` | High-performance alternative |
| Mixtral 8x7B | `mixtral-8x7b-32768` | Mixture-of-experts model |
| Gemma 2 9B | `gemma2-9b-it` | Lightweight option |

---

## 📚 Resources

- [LangChain Documentation](https://docs.langchain.com/)
- [Groq Console](https://console.groq.com/)
- [LangChain + Groq Integration](https://python.langchain.com/docs/integrations/chat/groq/)
- [LangChain Expression Language (LCEL)](https://python.langchain.com/docs/expression_language/)

---

## 📄 License

This project is for educational and experimentation purposes. Feel free to use and modify as needed.
