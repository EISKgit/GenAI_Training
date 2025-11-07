
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # AI Agents app routes
    path('api/', include("ai_agents.urls")),
]
