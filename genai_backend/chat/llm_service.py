from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage, HumanMessage
from .services import DjangoChatHistory
import logging
import time

logger = logging.getLogger('llm')


load_dotenv()

# ____Chat Service _______________________________

class ChatService:
    """Handles chat interactions using an LLM and session-based message history."""

    def __init__(self, session_id):

        """ Initialize the chat service. """
        self.session_id = session_id
        self.history = DjangoChatHistory(session_id=session_id)
        self.llm=ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)
        

    def chat(self, user_input):
        """ Process user input and return the model's response. """

        logger.info(f"User input received | session={self.session_id} | text='{user_input[:60]}'")

        self.history.add_message({"role":"user","content":user_input})

        messages = [
            HumanMessage(m["content"]) if m['role'] == 'user'
            else AIMessage(m['content'])
            for m in self.history.messages
        ]

        start_time = time.time()

        try:
            response = self.llm.invoke(messages)
            latency = round(time.time() - start_time, 2)
            answer = response.content

            self.history.add_message({'role':'assistant','content':answer})
            logger.info(f"LLM response generated | session={self.session_id} | latency={latency}s")
            return answer
        except Exception as e:
            logger.error(f"LLM invocation failed | session={self.session_id} | error={e}", exc_info=True)
            return "An error occurred while processing your request."

        

# __________________________________________________________________________