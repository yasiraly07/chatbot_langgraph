from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage, AIMessage
from langchain_groq import ChatGroq
from config import Config
import os

class State(TypedDict):
    messages: Annotated[list, add_messages]

def chatbot(state: State):
    """
    Chatbot implementation using Groq LLM.
    """
    # Initialize the Groq LLM
    # Make sure to set the GROQ_API_KEY environment variable
    try:
        # Set the API key from config
        if Config.GROQ_API_KEY:
            os.environ["GROQ_API_KEY"] = Config.GROQ_API_KEY
        
        llm = ChatGroq(
            model=Config.LLM_MODEL,
            temperature=Config.LLM_TEMPERATURE
        )
        
        # Get response from Groq
        response = llm.invoke(state["messages"])
        return {"messages": [response]}
    except Exception as e:
        # Fallback response if Groq is not configured
        error_message = f"Sorry, I encountered an error: {str(e)}. Please make sure you have set your GROQ_API_KEY environment variable."
        return {"messages": [AIMessage(content=error_message)]}

# Create the graph
builder = StateGraph(State)
builder.add_node("chatbot", chatbot)
builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)

# Compile the graph
graph = builder.compile()