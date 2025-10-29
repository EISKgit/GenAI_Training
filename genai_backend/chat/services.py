from langchain_community.chat_message_histories import ChatMessageHistory
from .models import ChatHistory
import logging

logger = logging.getLogger('chat')

# ── Django Chat History ─────────────────────────────────────

class DjangoChatHistory(ChatMessageHistory):
    """Handles persistent chat history using Django ORM."""

    def __init__(self, session_id):
        """Initialize with session_id and load existing messages."""
        super().__init__()

        # Bypass Pydantic's restriction
        object.__setattr__(self, "session_id", session_id)
        
        self.load_history()
        

    def load_history(self):
        """Load past messages for this session from the database."""
        qs = ChatHistory.objects.filter(session_id=self.session_id).order_by('timestamp')
        for msg in qs:
            self.add_message({'role': msg.role, 'content': msg.message})
        logger.info(f"Loaded {qs.count()} messages for session: {self.session_id}")

    def add_message(self, message):
        """Add message to memory and save it in the database."""
        super().add_message(message)
        ChatHistory.objects.create(
            session_id=self.session_id,
            role=message['role'],
            message=message['content']
        )
        logger.debug(f"Added message: role={message['role']}, session={self.session_id}")

                                                               
# ______________________________________________________________