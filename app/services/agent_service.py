from app.agents.chat_agent import ChatAgent
from app.agents.task_agent import TaskAgent

class AgentService:
    def __init__(self):
        self.chat_agent = ChatAgent()
        self.task_agent = TaskAgent()
        
    async def execute(self, route, text, user_id):
        if route == 'task':
            return await self.task_agent.run(text)
        return await self.chat_agent.run(text)
    
    