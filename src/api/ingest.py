from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from schemas.ingest import UploadParams
from services.ingest_service import IngestionService

router = APIRouter()
service = IngestionService()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...), params: UploadParams = Depends()):
    try:
        result = await service.process_file(file, params)
        return {"status": "success", "message": result}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
