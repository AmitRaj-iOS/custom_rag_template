import streamlit as st

from services.upload_service import handle_file_upload

st.set_page_config(page_title="RAG AI", layout="wide")

st.title("🚀 RAG Document Upload")

st.write("Upload your files to build your knowledge base")

# =========================================================
# 📤 Upload File
# =========================================================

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

        # =========================================================
        # 📊 Show Result
        # =========================================================

        st.json(result)

        st.subheader("Preview")

        for text in result["preview"]:
            st.write("•", text)