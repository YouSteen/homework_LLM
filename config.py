import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-4.1-mini"  # gpt-4.1-mini
EMBEDDING_MODEL = "text-embedding-3-small"

# ChromaDB Configuration
CHROMA_PERSIST_DIRECTORY = "./chroma_db"
COLLECTION_NAME = "book_summaries"

# File paths
BOOK_SUMMARIES_FILE = "book_summaries.txt"

# Chatbot Configuration
SYSTEM_PROMPT = """You are a helpful book recommendation assistant. You help users find books based on their interests, themes, or specific requests. 
When recommending a book, be conversational and explain why you think it would be a good match for their interests.
After making a recommendation, you will automatically get a detailed summary of the book to share with the user."""
