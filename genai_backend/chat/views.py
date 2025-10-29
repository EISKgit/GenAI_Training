from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .llm_service import ChatService
import logging


logger = logging.getLogger('chat')

# ____Chat API View_____________________________________

class ChatAPIView(APIView):
    """API endpoint for handling chat requests."""

    def post(self, request):
        """
        Handle POST requests to process a chat message.

        Expects:
            - session_id (str): Unique session identifier.
            - message (str): User's input message.

        Returns:
            Response: JSON containing the assistant's reply or an error message.
        """
        session_id = request.data.get("session_id")
        user_input= request.data.get("message")

        logger.debug(f"API POST received | session={session_id} | message='{user_input[:50]}'")


        if not session_id or not user_input:
            logger.warning("Invalid request: missing session_id or message")
            return Response({"error":"session_id and message required"}, status=status.HTTP_400_BAD_REQUEST)
        

        chat_service = ChatService(session_id)
        reply= chat_service.chat(user_input)
        logger.debug(f"Reply generated | session={session_id}")
        return Response({"reply":reply})
    

# ___________________________________________________________________