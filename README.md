# Home Energy Audit Chatbot API

## Overview

This project implements a FastAPI backend service for a Home Energy Audit Chatbot.

The API processes user messages, maintains basic in-memory chat sessions, and simulates interaction with an LLM using predefined responses.

---

## Setup

```bash
pip install -r requirements.txt
```

Run:

```bash
uvicorn main:app --reload
```

---

## Endpoint

POST

```text
/chat/turn
```

### Request

```json
{
  "user_message": "hello",
  "session_id": "session123"
}
```

### Response

```json
{
  "bot_response": "Hi there! How can I help with your energy audit today?",
  "session_id": "session123",
  "message_count": 1
}
```

---

## Example curl

```bash
curl -X POST http://127.0.0.1:8000/chat/turn -H "Content-Type: application/json" -d "{\"user_message\":\"hello\",\"session_id\":\"session123\"}"
```

---

## Session Management

Sessions are stored in memory using a Python dictionary.

Repeated requests with the same session_id reuse the existing session and increment the stored message count.