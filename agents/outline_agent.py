# agents/outline_agent.py

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Updated Client Configuration for Euri API
client = OpenAI(
    api_key=os.getenv("EURI_API_KEY"),
    base_url="https://api.euron.one/api/v1/euri"
)

def generate_outline(topic: str, context: str) -> str:
    prompt = f"""
    You are a content strategist. Based on the following topic and context, generate a detailed outline for a blog or script.

    Topic: {topic}

    Context:
    {context}

    Your outline should have:
    - Introduction
    - 4 to 6 major sections with headings
    - Bullet points under each section
    - A conclusion

    Make it clean and well-structured.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-nano",  # Updated to Euri model
            messages=[{"role": "user", "content": prompt}],
            temperature=0.5,
            max_tokens=800
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"[Error] {str(e)}"