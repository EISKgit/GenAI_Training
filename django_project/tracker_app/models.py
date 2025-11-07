from django.db import models
from django.utils import timezone

class TokenUsage(models.Model):
    provider = models.CharField(max_length=50)
    model_name = models.CharField(max_length=100)
    user_id = models.CharField(max_length=100, blank=True, null=True)
    prompt_tokens = models.IntegerField(default=0)
    completion_tokens = models.IntegerField(default=0)
    total_tokens = models.IntegerField(default=0)
    cost = models.FloatField(default=0.0)
    timestamp = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.provider} - {self.model_name} ({self.total_tokens} tokens)"
