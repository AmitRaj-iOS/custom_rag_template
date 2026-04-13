import os

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

from config.settings import (
    AZURE_OPENAI_API_KEY,
    VECTOR_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)


def run_ingestion(documents, source_name: str):
    """
    documents: list[str]
    """

    # =========================================================
    # 🔹 Prepare metadata (IMPROVED)
    # =========================================================
   # full_text = "\n".join(documents)
   # texts = [full_text]
    
    texts = documents
    metadatas = [
    {
        "source": source_name,
        "doc_id": i
    }
    for i in range(len(texts))
]
    # =========================================================
    # 🔹 Chunking
    # =========================================================
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    docs = splitter.create_documents(texts, metadatas=metadatas)

    # =========================================================
    # 🔹 Embeddings
    # =========================================================
    embeddings = OpenAIEmbeddings(api_key=AZURE_OPENAI_API_KEY)

# =========================================================
# 🔹 Load or Create Vector Store (FIXED)
# =========================================================
    faiss_index_path = os.path.join(VECTOR_DIR, "index.faiss")

    if os.path.exists(faiss_index_path):

        vector_store = FAISS.load_local(
            VECTOR_DIR,
            embeddings,
            allow_dangerous_deserialization=True
            )

        vector_store.add_documents(docs)

    else:
        vector_store = FAISS.from_documents(docs, embeddings)   
    
    # =========================================================
    # 🔹 Save
    # =========================================================
    vector_store.save_local(VECTOR_DIR)

    print(f"✅ Ingested {source_name} → {len(docs)} chunks")

    return {
        "chunks_created": len(docs)
    }