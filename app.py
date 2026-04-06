import streamlit as st

from services.upload_service import handle_file_upload
from retrieval import generate_answer, retrieve_documents

st.set_page_config(page_title="RAG AI", layout="wide")

st.title("🚀 RAG AI System")

# =========================================================
# 📤 Upload Section
# =========================================================
st.header("📂 Upload Documents")

uploaded_file = st.file_uploader(
    "Upload file",
    type=["pdf", "xlsx", "csv", "docx"]
)

if uploaded_file:

    if st.button("Upload & Process"):

        with st.spinner("Processing..."):

            result = handle_file_upload(
                uploaded_file.name,
                uploaded_file.read()
            )

        st.success("✅ Upload & Ingestion Complete!")

        st.json(result)

        st.subheader("Preview")

        for text in result["preview"]:
            st.write("•", text)

# =========================================================
# 🔍 Query Section (NEW 🚀)
# =========================================================
st.header("💬 Ask Questions")

query = st.text_input("Ask something from your documents")

if st.button("Get Answer"):

    if not query:
        st.warning("Please enter a question")
    else:
        with st.spinner("Thinking..."):

            # 🔹 Get Answer
            answer = generate_answer(query)

            # 🔹 Get Retrieved Docs (optional debug view)
            docs = retrieve_documents(query)

        st.subheader("🧠 Answer")
        st.write(answer)

        st.subheader("📄 Retrieved Context")

        for i, doc in enumerate(docs):
            st.write(f"**Chunk {i+1}:**")
            st.write(doc.page_content[:500])
            st.write("---")