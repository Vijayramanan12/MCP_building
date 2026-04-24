from app.agents.router_agent import RouterAgent
from app.agents.task_agent import TaskAgent
from app.agents.chat_agent import ChatAgent
from app.llm.client import Client
from app.memory.store import add_memory, get_recent_memory, search_memory

router_agent = RouterAgent()
task_agent = TaskAgent()
chat_agent = ChatAgent()
llm = Client()

async def handle_request(user_id: str, text: str):
    
    longTMemory = search_memory(user_id, text, limit=5)
    shortTMeamory = get_recent_memory(user_id, limit=4)
    
    seen = set()
    memory = []
    for msg in longTMemory + shortTMeamory:
        if msg["content"] not in seen:
            memory.append(msg)
            seen.add(msg["content"])
            
    add_memory(user_id, "user", text)
    route = await router_agent.route(text)
    if route == 'task':
        return await task_agent.run(text)
    else:
        messages = memory+[{"role": "user", "content": text}]
        response = await chat_agent.run(messages)
    add_memory(user_id, "assistant", response)
    return response
