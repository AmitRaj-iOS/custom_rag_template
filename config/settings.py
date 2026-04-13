import os
from dotenv import load_dotenv

# 🔄 Load environment variables
load_dotenv()

# =========================================================
# 🔐 API CONFIG
# =========================================================

import os
from dotenv import load_dotenv

# 🔄 Load environment variables
load_dotenv()

# =========================================================
# 🔐 AZURE OPENAI CONFIG (FIXED)
# =========================================================

AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")

# ⚠️ These MUST be deployment names (not model names)
AZURE_EMBEDDING_DEPLOYMENT = os.getenv("AZURE_EMBEDDING_DEPLOYMENT")
AZURE_CHAT_DEPLOYMENT = os.getenv("AZURE_CHAT_DEPLOYMENT")


#New Changes to Azure

# Validation
if not AZURE_OPENAI_API_KEY:
    raise ValueError("❌ AZURE_OPENAI_API_KEY not found in .env")

if not AZURE_OPENAI_ENDPOINT:
    raise ValueError("❌ AZURE_OPENAI_ENDPOINT not found in .env")

if not AZURE_EMBEDDING_DEPLOYMENT:
    raise ValueError("❌ AZURE_EMBEDDING_DEPLOYMENT not set")

if not AZURE_CHAT_DEPLOYMENT:
    raise ValueError("❌ AZURE_CHAT_DEPLOYMENT not set")


# =========================================================
# 📂 PATH CONFIG
# =========================================================

# Base folders (from .env or default)
BASE_PATH = os.getenv("BASE_PATH", "uploads")
VECTOR_PATH = os.getenv("VECTOR_PATH", "vectors")

# Root directory of project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Full absolute paths
UPLOAD_DIR = os.path.join(BASE_DIR, BASE_PATH)
VECTOR_DIR = os.path.join(BASE_DIR, VECTOR_PATH)

# Ensure directories exist
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(VECTOR_DIR, exist_ok=True)


# =========================================================
# ⚙️ RAG CONFIG (Customizable from ENV)
# =========================================================

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 300))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 50))
TOP_K = int(os.getenv("TOP_K", 5))
TEMPERATURE = float(os.getenv("TEMPERATURE", 0.7))


# =========================================================
# 🧠 MODEL CONFIG
# =========================================================



# =========================================================
# 🗂️ VECTOR STORE FILES
# =========================================================

INDEX_PATH = os.path.join(VECTOR_DIR, "index.faiss")
META_PATH = os.path.join(VECTOR_DIR, "meta.pkl")

DIMENSION = int(os.getenv("DIMENSION", 1536))  # for OpenAI embeddings


# =========================================================
# 🧪 DEBUG (Optional - remove in production)
# =========================================================

if __name__ == "__main__":
    print("🔐 API KEY Loaded:", bool(AZURE_OPENAI_API_KEY))
    print("📂 Upload Dir:", UPLOAD_DIR)
    print("📦 Vector Dir:", VECTOR_DIR)
    print("⚙️ Chunk Size:", CHUNK_SIZE)
    print("🔥 Temperature:", TEMPERATURE)