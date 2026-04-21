from app.agents.router_agent import RouterAgent
from app.services.agent_service import AgentService

router_agent = RouterAgent()
agent_service = AgentService()

async def handle_request(user_id: str, text: str):
    route = await router_agent.route(text)
    response = await agent_service.execute(route, text, user_id)
    return response
