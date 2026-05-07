from fastapi import FastAPI, UploadFile, File
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse

app = FastAPI()

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    return {"filename": file.filename}