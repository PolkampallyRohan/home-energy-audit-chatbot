from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Home Energy Audit Chatbot API",
    description="Backend API for processing single-turn chatbot messages with basic session management.",
    version="1.0.0"
)

sessions = {}


class ChatTurnRequest(BaseModel):
    user_message: str
    session_id: str


@app.get("/")
def root():
    return {"message": "Home Energy Audit Chatbot API is running."}


@app.post("/chat/turn")
def chat_turn(request: ChatTurnRequest):
    session_id = request.session_id
    user_message = request.user_message

    if session_id not in sessions:
        sessions[session_id] = {
            "messages": []
        }

    sessions[session_id]["messages"].append(user_message)

    message_lower = user_message.lower()

    if "hello" in message_lower:
        bot_response = "Hi there! How can I help with your energy audit today?"
    elif "solar" in message_lower:
        bot_response = "We can discuss solar options."
    else:
        bot_response = "This is a placeholder response from the home energy audit assistant."

    return {
        "bot_response": bot_response,
        "session_id": session_id,
        "message_count": len(sessions[session_id]["messages"])
    }