from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./sql_app.db"
    PROJECT_NAME: str = "AI Knowledge Graph Agent"
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "password"
    GROQ_API_KEY: str = "gsk_your_key_here"
    REDIS_URL: str = "redis://localhost:6379/0"

    class Config:
        env_file = ".env"
        #Tránh lỗi app bị crash
        extra = "ignore" 

settings = Settings()