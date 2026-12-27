
import os
from dotenv import load_dotenv
from openai import OpenAI
from pinecone import Pinecone

# Load environment variables
load_dotenv()

# Validate API credentials
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing in .env")

if not PINECONE_API_KEY:
    raise ValueError("PINECONE_API_KEY is missing in .env")

# Model configuration
EMBEDDING_MODEL = "text-embedding-3-small"
#LLM_MODEL = "gpt-6.3-astra"
LLM_MODEL = "gpt-4o-mini"

# Pinecone configuration
INDEX_NAME = os.getenv(
    "PINECONE_INDEX_NAME",
    "tm1-interview-coach"
)

NAMESPACE = os.getenv(
    "PINECONE_NAMESPACE",
    "tm1-pdf-documents"
)

TOP_K = 5

# Initialize OpenAI
client = OpenAI(
    api_key=OPENAI_API_KEY
)

# Initialize Pinecone
pc = Pinecone(
    api_key=PINECONE_API_KEY
)

# Connect to existing index
index = pc.Index(INDEX_NAME)

print("OpenAI initialized successfully!")
print("Pinecone connected successfully!")
print("Connected index:", INDEX_NAME)
print("Namespace:", NAMESPACE)
