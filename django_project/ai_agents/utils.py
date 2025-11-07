from ai_agents.agent_builder import AgentFactory
import os 

GROQ_API_KEY=os.getenv("GROQ_API_KEY")

def test_agent():
    """
    Test the AI agent with multiple tools.
    """
    factory = AgentFactory(api_key=GROQ_API_KEY)
    agent = factory.create_agent()

    # Example queries

    queries = [
        "What is the weather in Tokyo right now?",
        "Calculate 15 + 9",
        "Search for top AI trends 2025"
    ]

    for q in queries:
        print("\n------ Query:", q)
        response = agent.run(q)
        print("------- Response:", response)
