import os
from dotenv import load_dotenv
from langchain_openai import AzureOpenAIEmbeddings, AzureChatOpenAI

# =========================================================
# 🔹 LOAD ENV VARIABLES
# =========================================================
load_dotenv()

# IMPORTANT: Prevent OpenAI fallback
os.environ.pop("OPENAI_API_KEY", None)

# Read environment variables
API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")
EMBED_DEPLOYMENT = os.getenv("AZURE_EMBEDDING_DEPLOYMENT")
CHAT_DEPLOYMENT = os.getenv("AZURE_CHAT_DEPLOYMENT")

# =========================================================
# 🔹 CONFIG CHECK
# =========================================================
print("\n🔍 CONFIG CHECK")
print("API KEY:", API_KEY[:6] + "****" if API_KEY else None)
print("ENDPOINT:", ENDPOINT)
print("API VERSION:", API_VERSION)
print("EMBED DEPLOYMENT:", EMBED_DEPLOYMENT)
print("CHAT DEPLOYMENT:", CHAT_DEPLOYMENT)

assert API_KEY, "Missing AZURE_OPENAI_API_KEY"
assert ENDPOINT, "Missing AZURE_OPENAI_ENDPOINT"
assert EMBED_DEPLOYMENT, "Missing AZURE_EMBEDDING_DEPLOYMENT"
assert CHAT_DEPLOYMENT, "Missing AZURE_CHAT_DEPLOYMENT"

# =========================================================
# 🔹 TEST EMBEDDINGS (✅ FIXED)
# =========================================================
try:
    print("\n🧪 Testing Embeddings...")

    embeddings = AzureOpenAIEmbeddings(
        api_key=API_KEY,
        azure_endpoint=ENDPOINT,
        api_version=API_VERSION,
        azure_deployment=EMBED_DEPLOYMENT  # ✅ CORRECT PARAM
    )

    vector = embeddings.embed_query("Hello world")

    print("✅ Embedding SUCCESS")
    print("Vector length:", len(vector))

except Exception as e:
    print("❌ Embedding FAILED")
    raise e

# =========================================================
# 🔹 TEST CHAT COMPLETION (✅ FIXED)
# =========================================================
try:
    print("\n🧪 Testing Chat Model...")

    chat = AzureChatOpenAI(
        api_key=API_KEY,
        azure_endpoint=ENDPOINT,
        api_version=API_VERSION,
        azure_deployment=CHAT_DEPLOYMENT, # ✅ CORRECT PARAM
        temperature=1
    )

    response = chat.invoke("Say hello in one short sentence.")

    print("✅ Chat SUCCESS")
    print("Response:", response.content)

except Exception as e:
    print("❌ Chat FAILED")
    raise e