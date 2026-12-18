
# main.py

import os
import secrets

from dotenv import load_dotenv

# Charger les variables du fichier .env
load_dotenv()

from fastapi import Depends, FastAPI, HTTPException, Security
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, Field
from fastapi.responses import StreamingResponse


from graph import app_graph


# 1. Création de l'application FastAPI
api = FastAPI(
    title="LangGraph API",
    version="1.0.0"
)


# 2. Définition du header d'authentification
api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


# 3. Vérification de la clé API
def verify_api_key(
    key: str | None = Security(api_key_header)
) -> None:

    expected = os.getenv("API_KEY", "")

    if (
        not expected
        or not key
        or not secrets.compare_digest(key, expected)
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )


# 4. Modèle de validation de la requête
class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=4000
    )


# 5. Modèle de validation de la réponse
class ChatResponse(BaseModel):
    response: str


# 6. Endpoint de santé
@api.get("/health")
async def health():

    return {"status": "ok"}


# 7. Endpoint principal de chat
@api.post(
    "/v1/chat",
    response_model=ChatResponse,
    dependencies=[Depends(verify_api_key)]
)
async def chat(body: ChatRequest):

    config = {
        "configurable": {
            "thread_id": "user-42"
        }
    }

    result = await app_graph.ainvoke(
        {"message": body.message},
        config=config
    )

    return ChatResponse(
        response=result["response"]
    )

@api.post(
    "/v1/chat/stream",
    dependencies=[Depends(verify_api_key)]
)
async def chat_stream(body: ChatRequest):

    async def event_generator():

        async for chunk, metadata in app_graph.astream(
            {"message": body.message},
            stream_mode="messages"
        ):

            if isinstance(chunk.content, str) and chunk.content:
                yield chunk.content

    return StreamingResponse(
        event_generator(),
        media_type="text/plain"
    )
