# 🤖 Gemini LangGraph AI Agent

A lightweight, tool-using AI agent built with **Python**, **LangGraph**, and **Google Gemini**.

## 🌟 Features
- **Dynamic Tool Calling:** Evaluates user intent to determine whether to execute Python functions or generate standard LLM responses.
- **Custom Tool Execution:** Includes custom mathematical tools (`add`, `multiply`) integrated into a graph workflow.
- **Structured Output Parsing:** Processes modern LLM content signatures into clean terminal output.

## 🛠️ Tech Stack
- **Language:** Python 3.10+
- **Agent Orchestration:** LangGraph
- **LLM:** Google Gemini (`gemini-3.5-flash` via `langchain-google-genai`)
- **Environment Management:** `python-dotenv`

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone [https://github.com/YOUR_USERNAME/gemini-langgraph-agent.git](https://github.com/YOUR_USERNAME/gemini-langgraph-agent.git)
cd gemini-langgraph-agent
