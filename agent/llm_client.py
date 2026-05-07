import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv

current_dir = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(current_dir, ".env.example")) 
load_dotenv(os.path.join(current_dir, "../.env.example")) 

def get_llm():
    api_key = os.getenv("GROQ_API_KEY")
    
    if api_key:
        print(f"--- Đã kết nối Groq thành công với Key: {api_key[:10]}... ---")
    else:
        env_path = os.path.join(current_dir, "../.env.example")
        print(f"--- LỖI: Không tìm thấy file .env tại: {os.path.abspath(env_path)} ---")
        raise ValueError("Lỗi: Không tìm thấy GROQ_API_KEY trong file .env.example")
        
    return ChatGroq(
        temperature=0.1,
        model_name="llama-3.3-70b-versatile",
        groq_api_key=api_key
    )