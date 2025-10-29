from django.db import models

### Chat history Model ---

class ChatHistory(models.Model):
    session_id = models.CharField(max_length=100)
    role = models.CharField(max_length=10)  # "user" or "assistant"
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        return f"[{self.role}] {self.message[:50]}"
    
### Chat history Model ###

