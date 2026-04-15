from app.llm.client import Client

class TaskAgent:
    def __init__(self):
        self.llm = Client()
    
    async def run(self, text: str):
        prompt = f"""
        Break this into clear steps to solve:
        
        {text}
        """
        return self.llm.generate(prompt)