from app.agents.router_agent import RouterAgent
from app.agents.task_agent import TaskAgent
from app.agents.chat_agent import ChatAgent
from app.memory.store import add_memory, get_recent_memory, search_memory

router_agent = RouterAgent()
task_agent = TaskAgent()
chat_agent = ChatAgent()

async def handle_request(user_id: str, text: str):

    # Get both memory types (both now include timestamps)
    long_term = search_memory(user_id, text, limit=5)
    short_term = get_recent_memory(user_id, limit=10)

    # Merge, deduplicate by content, sort by timestamp → guaranteed order
    seen = set()
    merged = []
    for msg in long_term + short_term:
        if msg["content"] not in seen:
            merged.append(msg)
            seen.add(msg["content"])

    merged.sort(key=lambda x: x["timestamp"])

    # Strip timestamp before passing to LLM
    memory = [{"role": m["role"], "content": m["content"]} for m in merged]

    # Save user message
    add_memory(user_id, "user", text)

    route = await router_agent.route(text)

    if route == "task":
        response = await task_agent.run(text)
    else:
        messages = memory + [{"role": "user", "content": text}]
        response = await chat_agent.run(messages)

    # Save assistant response
    if isinstance(response, str):
        add_memory(user_id, "assistant", response)

    return response
