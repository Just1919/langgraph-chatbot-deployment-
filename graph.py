
import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import InMemorySaver


# 1. Load environment variables
load_dotenv()


# 2. Initialize the LLM once
llm = ChatOpenAI(
    model=os.getenv("MODEL_NAME", "gpt-4o-mini"),
    temperature=0.2,
    timeout=30,
    max_retries=2,
)


# 3. Define the chatbot node
async def chat_node(state: MessagesState):

    # Send the complete conversation history to the LLM
    response = await llm.ainvoke(state["messages"])

    # Add the AI response to the conversation history
    return {"messages": [response]}


# 4. Build the LangGraph workflow
builder = StateGraph(MessagesState)

builder.add_node("chat", chat_node)

builder.add_edge(START, "chat")
builder.add_edge("chat", END)


# 5. Configure the Checkpointer
memory = InMemorySaver()


# 6. Compile the graph
app_graph = builder.compile(
    checkpointer=memory
)
