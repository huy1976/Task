"""
Agent Node: Executor — Đọc kế hoạch và truy xuất dữ liệu từ Database.
"""
from state import AgentState

def execute_plan(state: AgentState) -> dict:
    """Node: Thực thi kế hoạch → Gom dữ liệu thô về (retrieved_context)."""
    plan = state.get("plan", [])

    # GIẢ LẬP DỮ LIỆU (Mock Data) ĐỂ TEST LUỒNG
    mock_context = [
        {"node": "LSTM", "type": "Concept", "description": "Mạng nơ-ron hồi quy dài ngắn"},
        {"node": "Spatial", "type": "Architecture", "description": "Cấu trúc không gian xử lý dữ liệu từ các khớp của cơ thể"},
        {"relation": "USED_IN", "source": "LSTM", "target": "Nhận dạng mẫu"}
    ]

    return {
        "retrieved_context": mock_context, 
        "current_step": len(plan)
    }