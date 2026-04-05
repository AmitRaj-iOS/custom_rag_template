import os
from config.settings import BASE_DIR
from dotenv import load_dotenv

load_dotenv()

ALLOWED_EXTENSIONS = [
    ext.strip().lower()
    for ext in os.getenv("ALLOWED_EXTENSIONS", ".xlsx,.xls,.csv,.pdf,.docx").split(",")
]

MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", 10))


def validate_file(filename: str, file_size: int):
    ext = os.path.splitext(filename)[1].lower()

    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError(f"Unsupported file type: {ext}")

    if file_size > MAX_FILE_SIZE_MB * 1024 * 1024:
        raise ValueError(f"File size exceeds {MAX_FILE_SIZE_MB}MB limit")

    return ext