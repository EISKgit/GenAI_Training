from django.urls import path
from .views import chat_with_agent

urlpatterns = [
    path("agent/", chat_with_agent),
]
