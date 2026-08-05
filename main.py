from fastapi import FastAPI

from models import ChatRequest, ChatResponse
from ai_chatbot import ask_ai

from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

@app.get("/")
def home():
    return FileResponse("static/index.html")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    answer = ask_ai(request.question)

    return ChatResponse(answer=answer)