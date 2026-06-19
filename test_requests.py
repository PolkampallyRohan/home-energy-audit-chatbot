import requests

url = "http://127.0.0.1:8000/chat/turn"

payloads = [
    {
        "user_message": "hello",
        "session_id": "session123"
    },
    {
        "user_message": "solar",
        "session_id": "session123"
    },
    {
        "user_message": "audit",
        "session_id": "session123"
    }
]

for payload in payloads:
    response = requests.post(url, json=payload)

    print("Request:")
    print(payload)

    print("Response:")
    print(response.json())

    print("-" * 50)