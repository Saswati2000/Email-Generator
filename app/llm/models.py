"""Configure the shared Groq chat model used by all LLM skills."""


from langchain_groq import ChatGroq  # Groq chat-model integration for LangChain.
from app.config.settings import settings  # Application environment configuration.




# Reuse this low-temperature model instance for consistent, focused responses.
llm = ChatGroq(
    model=settings.GROQ_MODEL,
    api_key=settings.GROQ_API_KEY,
    temperature=0.3
)
