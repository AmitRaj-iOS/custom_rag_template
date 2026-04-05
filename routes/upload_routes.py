from fastapi import APIRouter, UploadFile, File, HTTPException
from services.upload_service import handle_file_upload

router = APIRouter()


@router.post("/upload/", summary="Upload Excel/CSV/PDF")
async def upload_file(file: UploadFile = File(...)):
    try:
        contents = await file.read()

        result = handle_file_upload(file.filename, contents)

        return result

    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))