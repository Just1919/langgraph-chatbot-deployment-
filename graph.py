# graph.py
import os
from typing import TypedDict

from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver


class ChatState(TypedDict):
    message: str
    response: str


# The model is created ONCE, not on every request
llm = ChatOpenAI(
    model=os.getenv("MODEL_NAME", "gpt-4o-mini"),  # configurable model
    temperature=0.2,
    timeout=30,
    max_retries=2,
)


async def chat_node(state: ChatState) -> dict:
    result = await llm.ainvoke(state["message"])
    return {"response": result.content}


builder = StateGraph(ChatState)
builder.add_node("chat", chat_node)
builder.add_edge(START, "chat")
builder.add_edge("chat", END)

memory = InMemorySaver()

app_graph = builder.compile(
    checkpointer=memory
)