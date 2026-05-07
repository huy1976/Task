from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.endpoints import chat, upload
from app.core.database import engine, Base
import app.models  
from app.core.config import settings
from contextlib import asynccontextmanager

# Lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        # Ép SQLAlchemy tạo bảng dựa trên các model đã import
        await conn.run_sync(Base.metadata.create_all)
    print("---- DATABASE ĐÃ ĐƯỢC KHỞI TẠO XONG ----")
    
    yield
    await engine.dispose() 

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Backend API for Autonomous Graph-RAG Agent with Neo4j & SQLite",
    version="1.0.0",
    lifespan=lifespan 
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Kết nối Routes 
app.include_router(chat.router, prefix="/api", tags=["Chat & Agent"])
app.include_router(upload.router, prefix="/api", tags=["Upload"])

@app.get("/")
def read_root():
    return {
        "status": "Online",
        "message": f"{settings.PROJECT_NAME} is running successfully"
    }