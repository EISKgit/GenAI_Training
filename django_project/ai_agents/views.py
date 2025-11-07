from rest_framework.decorators import api_view
from rest_framework.response import Response
from .agent_builder import AgentFactory
import os 
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY=os.getenv("GROQ_API_KEY")

@api_view(["POST"])
def chat_with_agent(request):
    query = request.data.get("query", "")
    factory = AgentFactory(api_key=GROQ_API_KEY)
    agent = factory.create_agent()
    result = agent.run(query)
    return Response({"response": result})
