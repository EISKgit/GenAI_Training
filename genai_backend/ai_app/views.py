from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services.llm_response import get_response

def chat_with_ai(request):
    user_id = request.data.get("user_id")
    question = request.data.get("question")
    answer = get_response(user_id, question)

    return Response({"response":answer})

