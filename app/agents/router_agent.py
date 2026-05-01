from app.llm.client import Client

class RouterAgent:
    
    def __init__(self):
        self.llm = Client()        

    async def route(self, text: str):
        prompt = (
            "You are a routing agent. Classify the user's message into one of these categories:\n\n"
            "  - 'task' : user wants to list files, read a file from the filesystem, or search the web\n"
            "  - 'chat' : anything else (questions, conversation, general help)\n\n"
            "Reply with ONLY one word: task or chat\n\n"
            f"User message: {text}"
        )

        response = self.llm.generate(prompt).strip().lower()
        if response not in ['task', 'chat']:
            return 'chat'
        return response
