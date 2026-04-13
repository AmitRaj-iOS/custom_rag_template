import os

from langchain_community.vectorstores import FAISS
from langchain_openai import AzureOpenAIEmbeddings, AzureChatOpenAI

from config.settings import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_VERSION,
    AZURE_EMBEDDING_DEPLOYMENT,
    AZURE_CHAT_DEPLOYMENT,
    VECTOR_DIR,
    TOP_K,
    TEMPERATURE
)


# =========================================================
# 🔹 Load Vector Store
# =========================================================
def load_vector_store():
    embeddings = AzureOpenAIEmbeddings(
        api_key=AZURE_OPENAI_API_KEY,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_version=AZURE_OPENAI_API_VERSION,
        deployment=AZURE_EMBEDDING_DEPLOYMENT
    )

    vector_store = FAISS.load_local(
        VECTOR_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


# =========================================================
# 🔹 Retrieve Documents
# =========================================================
def retrieve_documents(query: str, top_k: int = TOP_K):
    vector_store = load_vector_store()

    retriever = vector_store.as_retriever(
        search_type="similarity_score_threshold",
        search_kwargs={
            "k": top_k,
            "score_threshold": 0.5
        }
    )

    results = retriever.invoke(query)

    print(f"\n📊 Retrieved {len(results)} documents\n")

    return results


# =========================================================
# 🔹 Generate Answer (RAG)
# =========================================================
def generate_answer(query: str):

    docs = retrieve_documents(query)

    if not docs:
        return "I don't know based on the provided data"

    print("\n🔍 Retrieved Docs:\n")
    for i, doc in enumerate(docs):
        print(f"\n--- Doc {i} ---")
        print(doc.page_content[:300])

    # Combine context
    context = "\n\n".join([doc.page_content for doc in docs])

    # Prompt
    prompt = f"""
You are a strict assistant.

Rules:
- Answer ONLY using the given context
- If the answer is not in the context, say:
  "I don't know based on the provided data"
- Do NOT guess or assume

Context:
{context}

Question:
{query}

Answer:
"""

    # ✅ Azure Chat Model
    llm = AzureChatOpenAI(
        api_key=AZURE_OPENAI_API_KEY,
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_version=AZURE_OPENAI_API_VERSION,
        deployment_name=AZURE_CHAT_DEPLOYMENT,
        temperature=TEMPERATURE
    )

    response = llm.invoke(prompt)

    return response.content