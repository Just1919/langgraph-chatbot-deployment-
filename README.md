# langgraph-fastapi-deployment
Expose a LangGraph AI application through a secure FastAPI REST API. 


# LangGraph + FastAPI: Deploying an AI Application

Build and deploy an AI application using **LangGraph, FastAPI, and OpenAI**. This project demonstrates how to expose a LangGraph workflow through a secure, asynchronous REST API.

## Overview

This project implements a simple AI chatbot powered by an OpenAI language model and orchestrated with LangGraph.

FastAPI provides the REST API interface, while LangGraph manages the execution of the AI workflow.

### Architecture

```text
Client (Postman / Frontend)
          |
          v
      FastAPI
          |
          v
   API Authentication
          |
          v
    LangGraph Workflow
          |
          v
       Chat Node
          |
          v
      OpenAI LLM
          |
          v
     JSON Response
```

## Features

<<<<<<< HEAD
- **LangGraph:** Build and execute an AI workflow using StateGraph.
- **FastAPI:** Expose the AI workflow through REST endpoints.
- **Asynchronous execution:** Use `async/await` and `ainvoke()` for non-blocking LLM calls.
- **Pydantic validation:** Validate incoming requests and outgoing responses.
- **API key authentication:** Protect endpoints using an HTTP header.
- **Health check:** Monitor API availability.
- **Streaming:** Stream LLM-generated content progressively.
- **Conversation persistence:** Explore LangGraph checkpointing with InMemorySaver.
=======
- **LangGraph:** Build and execute stateful AI workflows using StateGraph.
- **FastAPI:** Expose the AI workflow through REST endpoints.
- **Gradio:** Provide an interactive chatbot interface.
- **Asynchronous execution:** Use `async/await` and `ainvoke()` for non-blocking LLM calls.
- **Pydantic validation:** Validate API requests and responses.
- **API key authentication:** Protect API endpoints using an HTTP header.
- **Health check:** Monitor API availability.
- **Streaming:** Support progressive generation of LLM responses through the API.
- **Conversation memory:** Maintain conversational context using LangGraph checkpointing and `InMemorySaver`.
>>>>>>> 661a9dcc442043d7916f3972faa1fff405c77a4b

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangGraph | AI workflow orchestration |
| LangChain OpenAI | LLM integration |
| FastAPI | REST API development |
<<<<<<< HEAD
=======
| Gradio | Interactive chatbot interface |
>>>>>>> 661a9dcc442043d7916f3972faa1fff405c77a4b
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| Postman | API testing |
| Git & GitHub | Version control |

## Project Structure

```text
langgraph-fastapi-deployment/
│
<<<<<<< HEAD
├── main.py
├── graph.py
=======
├── main.py              # FastAPI application
├── graph.py             # LangGraph workflow
├── gradio_app.py        # Gradio chatbot interface
>>>>>>> 661a9dcc442043d7916f3972faa1fff405c77a4b
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Just1919/langgraph-fastapi-deployment.git

cd langgraph-fastapi-deployment
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux / macOS / WSL**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file based on `.env.example`.

```env
OPENAI_API_KEY=your_openai_api_key
API_KEY=your_secret_api_key
MODEL_NAME=gpt-4o-mini
```

Never commit your `.env` file or expose your API keys.

<<<<<<< HEAD
### 5. Run the application
=======
## Running the Applications

This project provides two ways to launch the chatbot.

### Option 1: FastAPI REST API

Start the API server:
>>>>>>> 661a9dcc442043d7916f3972faa1fff405c77a4b

```bash
uvicorn main:api --reload
```

The API will be available at:

<<<<<<< HEAD
http://127.0.0.1:8000

## API Endpoints
=======
`http://127.0.0.1:8000`

**API Documentation**

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI Schema: `http://127.0.0.1:8000/openapi.json`

### Option 2: Gradio Chatbot Interface

Start the Gradio application:

```bash
python gradio_app.py
```

Open the interface at:

`http://127.0.0.1:7860`

The Gradio interface allows users to interact with the LangGraph chatbot through a conversational web interface.

## FastAPI Endpoints
>>>>>>> 661a9dcc442043d7916f3972faa1fff405c77a4b

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API availability |
| POST | `/v1/chat` | Generate an AI response |
| POST | `/v1/chat/stream` | Stream the AI response |

### Example Request

<<<<<<< HEAD
**POST** `/v1/chat`

Headers:
=======
`POST /v1/chat`

**Headers:**
>>>>>>> 661a9dcc442043d7916f3972faa1fff405c77a4b

```http
Content-Type: application/json
X-API-Key: your_secret_api_key
```

<<<<<<< HEAD
Request body:
=======
**Request body:**
>>>>>>> 661a9dcc442043d7916f3972faa1fff405c77a4b

```json
{
  "message": "Explain how LangGraph works"
}
```

<<<<<<< HEAD
Example response:
=======
**Example response:**
>>>>>>> 661a9dcc442043d7916f3972faa1fff405c77a4b

```json
{
  "response": "LangGraph is a framework for building stateful AI applications..."
}
```

<<<<<<< HEAD
## API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: http://127.0.0.1:8000/docs
- OpenAPI Schema: http://127.0.0.1:8000/openapi.json

=======
>>>>>>> 661a9dcc442043d7916f3972faa1fff405c77a4b
## Testing with Postman

1. Start the FastAPI server.
2. Create a POST request to `/v1/chat`.
3. Configure the `Content-Type` and `X-API-Key` headers.
4. Send a JSON request containing the user message.
5. Inspect the generated AI response.

## Learning Objectives

This project explores important concepts in AI Engineering and LLMOps:

- Building stateful workflows with LangGraph.
- Integrating LLMs into backend applications.
- Designing asynchronous REST APIs.
<<<<<<< HEAD
=======
- Developing interactive AI interfaces with Gradio.
>>>>>>> 661a9dcc442043d7916f3972faa1fff405c77a4b
- Implementing API authentication.
- Validating structured inputs and outputs.
- Streaming LLM responses.
- Managing conversation state with checkpointing.

## Future Improvements

- Persistent conversation storage with PostgreSQL.
- Docker containerization.
- Automated testing with Pytest.
- API monitoring and structured logging.
- Deployment to AWS, GCP, or Azure.
- Improved authentication and user management.

## Author

**Yawo Justin DJAKAS**

Data Scientist | Designing & Building AI Systems | LLMOps | MLOps | Instructor

- [LinkedIn](https://linkedin.com/in/yawo-justin-djakas)
- [GitHub](https://github.com/Just1919)
- [Medium](https://medium.com/@justindjakas)
