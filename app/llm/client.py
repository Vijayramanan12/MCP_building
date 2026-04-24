from openai import OpenAI
import httpx
from app.config import BASE_URL
import dotenv
import os

dotenv.load_dotenv()
LM_API_KEY = os.getenv("API_KEY")

class Client:
    def __init__(self):
        self.client = OpenAI(
            base_url = BASE_URL,
            api_key = LM_API_KEY,
            http_client=httpx.Client(follow_redirects=True)
        )
    
    def generate(self, user_input: str):
        response = self.client.chat.completions.create(
            model = "openai/nemotron-3-nano-4b",
            messages = [{"role": "user", "content": user_input}]
        )
        return response.choices[0].message.content
    
    def generate_chat(self, messages):
        response = self.client.chat.completions.create(
            model = "openai/nemotron-3-nano-4b",
            messages = messages
        )
        return response.choices[0].message.content