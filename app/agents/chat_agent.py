from app.llm.client import Client

class ChatAgent:
    def __init__(self):
        self.llm = Client()
        
    async def run(self, messages: list):
        return self.llm.generate_chat(messages)
