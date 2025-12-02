# agents/image_agent.py

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# 1. Configure the Client for Euri (The Third-Party Proxy)
client = OpenAI(
    api_key=os.getenv("EURI_API_KEY"),
    base_url="https://api.euron.one/api/v1/euri"
)

def generate_image(topic: str) -> str:
    prompt = f"A high-quality, professional, AI-generated illustration for: {topic}"

    try:
        response = client.images.generate(
            # Start with the standard OpenAI model.
            # If Euri requires FLUX, change this string to: "black-forest-labs/FLUX.1-schnell"
            model="dall-e-3",  
            prompt=prompt,
            n=1,
            size="1024x1024"
        )
        image_url = response.data[0].url
        return image_url

    except Exception:
        # 2. Custom Error Message masking the actual error
        return "Upgrade to Euri premium plan for image generation."