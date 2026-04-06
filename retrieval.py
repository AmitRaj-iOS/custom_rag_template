import os

from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

from config.settings import OPENAI_API_KEY, VECTOR_DIR


# =========================================================
# 🔹 Load Vector Store
# =========================================================
def load_vector_store():
    embeddings = OpenAIEmbeddings(api_key=OPENAI_API_KEY)

    vector_store = FAISS.load_local(
        VECTOR_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


# =========================================================
# 🔹 Retrieve Documents
# =========================================================
def retrieve_documents(query: str, top_k: int = 5):
    vector_store = load_vector_store()

    results = vector_store.similarity_search(
        query,
        k=top_k
    )

    return results


# =========================================================
# 🔹 Generate Answer (RAG)
# =========================================================
def generate_answer(query: str):
    docs = retrieve_documents(query)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer the question based only on the context below.

    Context:
    {context}

    Question:
    {query}
    """

    llm = ChatOpenAI(api_key=OPENAI_API_KEY)

    response = llm.invoke(prompt)

    return response.content


# =========================================================
# 🔹 Test (optional)
# =========================================================
if __name__ == "__main__":
    query = "What is AI Chatbot System?"

    answer = generate_answer(query)

    print("\n🧠 Answer:\n")
    print(answer)