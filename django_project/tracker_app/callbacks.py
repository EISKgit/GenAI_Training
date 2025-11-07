from langchain.callbacks.base import BaseCallbackHandler
from .models import TokenUsage
import logging
import tiktoken  

logger = logging.getLogger(__name__)

class TokenTrackerCallback(BaseCallbackHandler):
    """Tracks token usage for any LangChain-supported LLM."""

    def __init__(self, user_id=None, provider="unknown", model_name="unknown", cost_per_1k_tokens=0.0):
        self.user_id = user_id
        self.provider = provider
        self.model_name = model_name
        self.cost_per_1k_tokens = cost_per_1k_tokens

    def estimate_tokens(self, text):
        """Estimate tokens using tiktoken (for fallback)."""
        try:
            enc = tiktoken.get_encoding("cl100k_base")  # universal tokenizer
            return len(enc.encode(text))
        except Exception:
            return len(text.split())  # fallback (rough estimate)

    def on_llm_end(self, response, **kwargs):
        try:
            usage = getattr(response, "usage_metadata", None)
            if usage:
                prompt_tokens = usage.get("input_tokens", 0)
                completion_tokens = usage.get("output_tokens", 0)
            else:
                logger.warning("No token usage metadata available; estimating manually.")
                # Estimate using text length
                generations = getattr(response, "generations", [[]])[0]
                text_out = generations[0].text if generations else ""
                prompt_tokens = self.estimate_tokens(text_out) // 2
                completion_tokens = self.estimate_tokens(text_out) // 2

            total_tokens = prompt_tokens + completion_tokens
            cost = (total_tokens / 1000.0) * self.cost_per_1k_tokens

            TokenUsage.objects.create(
                provider=self.provider,
                model_name=self.model_name,
                user_id=self.user_id,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                cost=cost
            )
            logger.info(f"Token usage stored for {self.provider} ({self.model_name}): {total_tokens} tokens, ${cost:.4f}")

        except Exception as e:
            logger.error(f"Error tracking token usage: {e}")
