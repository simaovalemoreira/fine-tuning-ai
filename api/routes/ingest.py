from fastapi import APIRouter, UploadFile, File
from embeddings.embed import process_files

router = APIRouter()

@router.post("/")
async def ingest_files(files: list[UploadFile] = File(...)):
    job_id = await process_files(files)
    return {"status": "accepted", "job_id": job_id}
