from fastapi import APIRouter
from pydantic import BaseModel
import os
import openai

router = APIRouter()

# Load key from environment
OPENAI_KEY = os.getenv("OPENAI_API_KEY")
if OPENAI_KEY:
    openai.api_key = OPENAI_KEY


class ChatIn(BaseModel):
    query: str


@router.post("/")
def chat(payload: ChatIn):
    if not OPENAI_KEY:
        return {
            "answer": "⚠️ OpenAI API key not configured. "
                      "Please set the environment variable OPENAI_API_KEY to enable chatbot."
        }

    system_prompt = (
        "You are LandWise AI Assistant — an intelligent, concise real-estate guide. "
        "Answer clearly and use the context of land prices, circle rates, "
        "market demand, and connectivity where applicable."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": payload.query},
    ]

    try:
        resp = openai.ChatCompletion.create(
            model="gpt-4o-mini",   # you can switch to "gpt-4o" if available
            messages=messages,
            max_tokens=300,
            temperature=0.7,
        )
        answer = resp["choices"][0]["message"]["content"]
        return {"answer": answer}

    except Exception as e:
        return {"answer": f"❌ Chatbot error: {str(e)}"}

