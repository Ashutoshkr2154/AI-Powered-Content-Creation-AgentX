# agents/research_agent.py

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Updated Client Configuration for Euri API
client = OpenAI(
    api_key=os.getenv("EURI_API_KEY"),
    base_url="https://api.euron.one/api/v1/euri"
)

def research_topic(topic: str) -> str:
    prompt = f"""
    You are a research assistant. Provide a detailed overview of the topic: "{topic}".
    Include current trends, background, and important points to include in a blog or content.
    Make it factual and helpful for content creation.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-nano",  # Updated to Euri model
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=700
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"[Error] {str(e)}"