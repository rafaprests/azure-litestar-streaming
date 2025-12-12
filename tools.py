from openai import OpenAI
from agents import function_tool
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

@function_tool
def generate_image(prompt: str) -> dict:
    """Generates an image based on the provided prompt."""
    response = client.images.generate(
        model="dall-e-3",
        prompt=prompt,
        n=1,
        size="1024x1024"
    )
    return {
        "url": response.data[0].url,
    }

@function_tool
def edit_image(prompt: str, image_base64: str) -> dict:
    """Edits an image based on the provided prompt and base64-encoded image."""
    response = client.images.edit(
        model="dall-e-3",
        prompt=prompt,
        image=image_base64,
        size="1024x1024"
    )
    return {
        "url": response.data[0].url,
    }