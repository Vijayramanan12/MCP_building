from openai import OpenAI
import httpx
from app.config import BASE_URL
import datetime

today = datetime.datetime.now().strftime("%A, %B %d %Y, %I:%M %p")

class Client:
    def __init__(self):
        self.client = OpenAI(
            base_url = BASE_URL,
            api_key = "sk-lm-2teETsBf:tdEgCexCtiztiiAyOlc3",
            http_client=httpx.Client(follow_redirects=True)
        )
    
    def generate(self, user_input: str):
        response = self.client.chat.completions.create(
            model = "openai/qwen3-4b",
            messages = [{"role": "user", "content": user_input, "today": today}]
        )
        return response.choices[0].message.content