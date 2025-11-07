from langchain_groq import ChatGroq
from tracker_app.callbacks import TokenTrackerCallback
from .base_llm import BaseLLMEngine
from dotenv import load_dotenv
# import os

# GROQ_API_KEY=os.getenv("GROQ_API_KEY")

load_dotenv()

def get_groq_engine(user_id=None):
    callback = TokenTrackerCallback(
        user_id=user_id,
        provider="Groq",
        model_name="llama-3.3-70b-versatile",
        cost_per_1k_tokens=0.001  # example cost
    )

    llm = ChatGroq(
        temperature=0.2,
        model="llama-3.3-70b-versatile",
        # api_key=GROQ_API_KEY,
        callbacks=[callback]
    )

    return BaseLLMEngine(llm=llm, provider="Groq", model_name="llama3-70b-8192", callbacks=[callback])
