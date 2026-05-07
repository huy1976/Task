"""
Agent Node: Synthesizer — Tổng hợp context thành câu trả lời cuối cùng chuẩn JSON.
"""

import json
from langchain_core.messages import SystemMessage, HumanMessage
from state import AgentState

SYNTHESIS_PROMPT = """Bạn là trợ lý nghiên cứu khoa học cốt lõi của hệ thống GraphRAG.

Dựa trên thông tin từ Knowledge Graph và Kế hoạch bên dưới, hãy trả lời câu hỏi của người dùng.
LUẬT QUAN TRỌNG:
1. Trả lời bằng tiếng Việt, dùng Markdown để format câu trả lời chính (## Heading, * List).
2. Chỉ dùng thông tin từ Context được cung cấp, KHÔNG bịa đặt. Nếu thiếu thông tin, nói rõ "Tài liệu không đề cập...".
3. Trích dẫn tên paper hoặc node/edge nếu có.

BẮT BUỘC trả về ĐÚNG định dạng JSON sau (không chứa markdown code block bao quanh JSON):
{
    "answer": "Câu trả lời chi tiết của bạn...",
    "sources": ["Trích dẫn nguồn 1", "Trích dẫn nguồn 2"],
    "graph_data": {
        "nodes": ["Thực thể 1", "Thực thể 2"],
        "edges": ["Quan hệ 1", "Quan hệ 2"]
    }
}"""

def synthesize_answer(state: AgentState) -> dict:
    """Node: Tổng hợp context → câu trả lời định dạng JSON."""
    from llm_client import get_llm

    llm = get_llm().bind(response_format={"type": "json_object"})

    context = state.get("retrieved_context", [])
    plan = state.get("plan", [])
    
    context_text = json.dumps(context, ensure_ascii=False, indent=2, default=str)

    response = llm.invoke([
        SystemMessage(content=SYNTHESIS_PROMPT),
        HumanMessage(content=(
            f"Câu hỏi: {state['user_query']}\n\n"
            f"Kế hoạch đã chạy:\n" + "\n".join(f"  {i+1}. {s}" for i, s in enumerate(plan))
            + f"\n\nContext thô thu thập được:\n{context_text}"
        )),
    ])

    try:
        parsed_response = json.loads(response.content)
    except json.JSONDecodeError:
        parsed_response = {
            "answer": response.content,
            "sources": [],
            "graph_data": {"nodes": [], "edges": []}
        }

    return {
            "final_answer": {
                "answer": parsed_response.get("answer"),
                "sources": parsed_response.get("sources"),
                "graph_data": parsed_response.get("graph_data"),
                "reasoning_steps": state.get("plan", []) 
            },
            "messages": state.get("messages", []) + [response],
        }