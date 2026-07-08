from fastapi import FastAPI
from pydantic import BaseModel

from ai.client import ask_ai

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"status": "JARVIS-XTREME Server Running"}


@app.post("/chat")
def chat(request: ChatRequest):
    reply = ask_ai(request.message)
    return {
        "reply": reply
    }

