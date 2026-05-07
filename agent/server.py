from fastapi import FastAPI
from pydantic import BaseModel
from main import agent_app 

app = FastAPI(title="GraphRAG Agent Service")

class AgentRequest(BaseModel):
    query: str
    session_id: str = "default"

@app.post("/run-agent")
async def run_agent_endpoint(request: AgentRequest):
    
    initial_state = {
        "user_query": request.query,
        "plan": [],
        "retrieved_context": [],
        "messages": []
    }
    result = agent_app.invoke(initial_state)
    return {
        "answer": result["final_answer"]["answer"], 
        "plan": result.get("plan", []), 
        "sources": result["final_answer"].get("sources", []),
        "graph_data": result["final_answer"].get("graph_data", {})
    }