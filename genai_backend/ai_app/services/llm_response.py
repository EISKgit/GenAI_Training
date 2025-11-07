from langchain_groq import ChatGroq
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain_core.prompts import PromptTemplate
from genai_backend.chat.utility.context_service import ContextRetriever
from genai_backend.chat.services import DjangoChatHistory
from dotenv import load_dotenv
import logging
import os

load_dotenv()

logger = logging.getLogger(__name__)

# ========== 1 Get LLM ==================================================
def get_llm():
    """
    Initialize Groq LLM for response generation.
    """
    try:
        llm = ChatGroq(
            temperature=0.2,
            model="llama-3.3-70b-versatile",
            api_key=os.getenv("GROQ_API_KEY")
        )
        logger.info("Groq LLM initialized successfully.")
        return llm
    except Exception as e:
        logger.error(f"Failed to initialize Groq LLM: {e}", exc_info=True)
        raise


# ========== 2 Get Prompt ==============================================
def get_prompt():
    """
    Define the prompt structure for the LLM.
    """
    template = """
    You are a helpful assistant. Use the following context and chat history to answer user queries accurately.

    Context:
    {context}

    Chat History:
    {chat_history}

    User Question:
    {question}

    Provide a clear, concise, and informative answer.
    """

    return PromptTemplate(
        input_variables=["context", "chat_history", "question"],
        template=template,
    )


# ========== 3 Generate LLM Response ====================================
def get_response(user_id: str, question: str):
    """
    Generate a response using:
    - Groq LLM
    - Qdrant vector retrieval (via ContextRetriever)
    - Persistent chat history (via DjangoChatHistory)
    """

    try:
        logger.info(f"Generating response for user: {user_id}, question: {question}")

        # 1 Retrieve context from Qdrant
        retriever = ContextRetriever(collection_name="local")
        context = retriever.get_relevant_context(question)
        logger.debug(f"Retrieved context for question: {context[:300]}...")

        # 2 Load chat history from DB
        chat_history_obj = DjangoChatHistory(session_id=user_id)
        chat_history = chat_history_obj.messages  # messages = list of dicts [{role, content}, ...]

        # 3 Create memory (for in-session summarization)
        memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
        for msg in chat_history:
            memory.chat_memory.add_message(msg)

        # 4 Initialize LLM and prompt
        llm = get_llm()
        prompt = get_prompt()

        # 5 Build conversational retrieval chain
        qa_chain = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=retriever.vdb,  # Using underlying vector DB for retrieval
            memory=memory,
            combine_docs_chain_kwargs={"prompt": prompt}
        )

        # 6 Run inference
        response = qa_chain.invoke({"question": question, "chat_history": chat_history})
        answer = response.get("answer", "No response generated.")

        # 7 Save user + bot messages
        chat_history_obj.add_message({"role": "user", "content": question})
        chat_history_obj.add_message({"role": "assistant", "content": answer})

        logger.info(f"Response generated successfully for user {user_id}")
        return answer

    except Exception as e:
        logger.error(f"Error generating LLM response: {e}", exc_info=True)
        return "Sorry, I encountered an issue generating a response."
