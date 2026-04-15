class RouterAgent:
    async def route(self, text:str):
        text = text.lower()
        if any(word in text for word in ['plan', 'steps', 'how to', 'build']):
            return 'task'
        return 'chat'