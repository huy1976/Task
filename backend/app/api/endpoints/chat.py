import httpx
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.models import ChatHistory  
from pydantic import BaseModel

router = APIRouter()

class ChatMessage(BaseModel):
    message: str
    session_id: str = "default_session"

@router.post("/chat")
async def chat_endpoint(payload: ChatMessage, db: AsyncSession = Depends(get_db)):
    try:
        #GỌI SANG AGENT SERVICE (Port 8001)
        async with httpx.AsyncClient(timeout=30.0) as client:
            agent_response = await client.post(
                "http://localhost:8001/run-agent",
                json={"query": payload.message, "session_id": payload.session_id}
            )
            
        if agent_response.status_code != 200:
            raise Exception("Agent Service đang bị lỗi hoặc không phản hồi!")
        agent_data = agent_response.json()

        answer_content = agent_data.get("answer") or agent_data.get("final_answer", {}).get("answer", "")
        plan_content = agent_data.get("plan") or agent_data.get("reasoning_steps", [])
        sources_content = agent_data.get("sources") or agent_data.get("final_answer", {}).get("sources", [])
        graph_content = agent_data.get("graph_data") or agent_data.get("final_answer", {}).get("graph_data", {"nodes": [], "edges": []})

        bot_reply_text = str(answer_content) if answer_content else "Lỗi tổng hợp câu trả lời."

        new_chat = ChatHistory(
            user_message=payload.message, 
            bot_response=bot_reply_text
        )
        db.add(new_chat)
        await db.commit()      
        await db.refresh(new_chat) 

        return {
            "id": new_chat.id,
            "answer": bot_reply_text,
            "reasoning_steps": plan_content, 
            "sources": sources_content,
            "graph_data": graph_content,
            "created_at": new_chat.created_at
        } 
    except Exception as e:
        if 'db' in locals():
            await db.rollback()
        print(f"--- LỖI TẠI CHAT ENDPOINT: {str(e)} ---")
        raise HTTPException(status_code=500, detail=str(e))