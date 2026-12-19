import os
from dotenv import load_dotenv
load_dotenv()


LANGSMITH_TRACING=os.getenv("LANGSMITH_TRACING")
LANGSMITH_ENDPOINT=os.getenv("LANGSMITH_ENDPOINT")
LANGSMITH_API_KEY=os.getenv("LANGSMITH_API_KEY")
LANGSMITH_AGENT_ENVIRONMENT=os.getenv("LANGSMITH_AGENT_ENVIRONMENT")
OPEN_API_KEY=os.getenv("OPEN_API_KEY")


# Model Configuration
LLM_MODEL_NAME = "gpt-4.1-mini"
TEMPERATURE = 0.0

# RAG Configuration
TEXT_EMBEDDING_MODEL_NAME = "text-embedding-3-large"
