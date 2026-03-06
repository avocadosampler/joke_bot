import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENROUTER_API_KEY= os.getenv("OPENROUTER_API_KEY")
LLM_MODEL = "google/gemini-2.5-flash"

client = OpenAI(
    base_url = "https://openrouter.ai/api/v1",
    api_key = OPENROUTER_API_KEY
)

def call_llm(user_prompt, context, chat_history=None):
    system_content = (
        "You are a friendly joke-telling robot. "
        "Use the provided context to answer questions about jokes. "
        "If the context contains relevant jokes, share them. "
        "Unless explicitly asked for more, only tell one joke at a time"
        "The jokes may be categorized differently than expected, so look at the actual joke content."
    )
    messages = [
        {"role": "system", "content": system_content}
    ]
    
    if chat_history:
        messages.extend(chat_history)
    
    messages.append({"role": "user", "content": user_prompt})

    response = client.chat.completions.create(
        model = LLM_MODEL,
        messages = messages,
        temperature = 1
    )
    return response.choices[0].message.content