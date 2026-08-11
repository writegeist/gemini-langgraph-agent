import os
from typing import Annotated, Sequence
from typing_extensions import TypedDict

from dotenv import load_dotenv
from langchain_core.messages import BaseMessage
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

# 1. Load environment variables from .env
load_dotenv()

# 2. Define tools for the agent to use
@tool
def add(a: float, b: float) -> float:
    """Adds two numbers together."""
    return a + b

@tool
def multiply(a: float, b: float) -> float:
    """Multiplies two numbers together."""
    return a * b

tools = [add, multiply]

# 3. Initialize Gemini model and bind tools
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0
)
llm_with_tools = llm.bind_tools(tools)

# 4. Define Agent State and Model Node
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

def call_model(state):
    messages = state["messages"]
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}

# 5. Build the LangGraph Workflow
workflow = StateGraph(AgentState)

workflow.add_node("agent", call_model)
workflow.add_node("tools", ToolNode(tools))

workflow.add_edge(START, "agent")

def should_continue(state):
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return END

workflow.add_conditional_edges("agent", should_continue, ["tools", END])
workflow.add_edge("tools", "agent")

app = workflow.compile()

# 6. Interactive Terminal Loop (REPLACES THE OLD LOOP)
if __name__ == "__main__":
    print("Gemini AI Agent Active! Type 'exit' to quit.\n")
    while True:
        user_input = input("User: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        
        inputs = {"messages": [("user", user_input)]}
        for chunk in app.stream(inputs, stream_mode="values"):
            final_message = chunk["messages"][-1]
        
        # Format Gemini's structured response into clean text
        content = final_message.content
        if isinstance(content, list):
            text_parts = [
                block["text"] for block in content 
                if isinstance(block, dict) and "text" in block
            ]
            response_text = "".join(text_parts)
        else:
            response_text = str(content)
            
        print(f"\nAgent: {response_text}\n")