from openai import OpenAI
import httpx
from app.config import BASE_URL
import datetime
import dotenv
import os

dotenv.load_dotenv()
LM_API_KEY = os.getenv("API_KEY")

today = datetime.datetime.now().strftime("%A, %B %d %Y, %I:%M %p")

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
            messages = [{"role": "user", "content": user_input, "today": today}]
        )
        return response.choices[0].message.content