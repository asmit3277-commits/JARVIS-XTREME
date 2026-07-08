import requests
from config.settings import OPENROUTER_API_KEY, MODEL

URL = "https://openrouter.ai/api/v1/chat/completions"

messages = [
    {
        "role": "system",
        "content": (
            "You are JARVIS-XTREME, an intelligent AI assistant. "
            "Always call the user 'Boss'. "
            "Remember the conversation context."
        )
    }
]

def ask_ai(user_message):
    global messages

    messages.append({
        "role": "user",
        "content": user_message
    })

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": messages
    }

    try:
        response = requests.post(URL, headers=headers, json=data, timeout=30)
        response.raise_for_status()

        result = response.json()

        answer = result["choices"][0]["message"]["content"]

        messages.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except Exception as e:
        return f"AI Error: {e}"
