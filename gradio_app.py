
import gradio as gr

from graph import app_graph
from langchain_core.messages import HumanMessage


# Chat function
async def chat_fn(message, history, request: gr.Request):

    # Unique ID for each Gradio session
    config = {
        "configurable": {
            "thread_id": request.session_hash
        }
    }

    # Send the new user message to LangGraph
    result = await app_graph.ainvoke(
        {
            "messages": [
                HumanMessage(content=message)
            ]
        },
        config=config
    )

    # Retrieve the latest AI response
    return result["messages"][-1].content


# Gradio interface
demo = gr.ChatInterface(
    fn=chat_fn,
    title="LangGraph Chatbot",
    description="Chatbot powered by LangGraph and OpenAI",
    chatbot=gr.Chatbot()
)


if __name__ == "__main__":
    demo.launch()
