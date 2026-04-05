import os
import uuid

from config.settings import UPLOAD_DIR
from utils.validators import validate_file
from services.file_service import process_file
from services.ingestion_service import run_ingestion

def handle_file_upload(file_name: str, contents: bytes):
    file_size = len(contents)

  
    ext = validate_file(file_name, file_size)

   
    unique_name = f"{uuid.uuid4()}_{file_name}"
    file_path = os.path.join(UPLOAD_DIR, unique_name)

  
    with open(file_path, "wb") as buffer:
        buffer.write(contents)


    documents = process_file(file_path, ext)

    ingestion_result = run_ingestion(documents, unique_name)

    return {
        "original_name": file_name,
        "saved_as": unique_name,
        "file_type": ext,
        "documents_count": len(documents),
        "chunks_created": ingestion_result["chunks_created"],
        "preview": documents[:2]
    }