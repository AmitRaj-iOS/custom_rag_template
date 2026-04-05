import os
from dotenv import load_dotenv

# 🔄 Load environment variables
load_dotenv()

# =========================================================
# 🔐 API CONFIG
# =========================================================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("❌ OPENAI_API_KEY not found in .env")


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

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")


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
    print("🔐 API KEY Loaded:", bool(OPENAI_API_KEY))
    print("📂 Upload Dir:", UPLOAD_DIR)
    print("📦 Vector Dir:", VECTOR_DIR)
    print("⚙️ Chunk Size:", CHUNK_SIZE)
    print("🔥 Temperature:", TEMPERATURE)