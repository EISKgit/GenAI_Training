from langchain.agents import initialize_agent, AgentType
from langchain.prompts import MessagesPlaceholder
from langchain_groq import ChatGroq
from ai_agents.tools.calculator import calculator_tool
from ai_agents.tools.search_tool import web_search_tool
from ai_agents.tools.weather_tool import weather_tool
import logging
import os
from dotenv import load_dotenv

load_dotenv()
model = os.getenv("model")

logger = logging.getLogger(__name__)

class AgentFactory:
    """
    Builds LLM agents with attached tools.
    """

    def __init__(self, provider="Groq", model_name=model, api_key=None):
        self.provider = provider
        self.model_name = model_name
        self.api_key = api_key
        self.llm = self._load_llm()

    def _load_llm(self):
        """
        Initialize an LLM (Groq by default).
        """
        try:
            llm = ChatGroq(
                model=self.model_name,
                api_key=self.api_key,
                temperature=0.2
            )
            return llm
        except Exception as e:
            logger.error(f"LLM initialization failed: {e}")
            raise

    def create_agent(self, tool_list=None):
        """
        Creates a LangChain agent with dynamic tools.
        Includes prompt structure to reduce output parsing errors.
        """
        tools = tool_list or [calculator_tool, web_search_tool, weather_tool]

        # --- Custom structured prompt ---
        prefix = """You are an intelligent AI agent.
Use the following format when reasoning or using tools:
Thought: describe your reasoning
Action: the name of the tool to use (or 'Final Answer' if done)
Action Input: the input to that tool
Observation: the tool's output
Final Answer: the answer to the user query
"""

        agent = initialize_agent(
            tools=tools,
            llm=self.llm,
            agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True,
            handle_parsing_errors=True,
            agent_kwargs={
                "system_message": prefix, 
            },
        )
        return agent
