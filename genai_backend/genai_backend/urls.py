from django.contrib import admin
from django.urls import path
from chat.views import ChatAPIView

urlpatterns = [
    path("admin/", admin.site.urls),
    path('api/chat/',ChatAPIView.as_view(), name='chat_api'),
 
 ]  
