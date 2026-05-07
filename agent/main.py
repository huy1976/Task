from langgraph.graph import StateGraph, END
from state import AgentState
from nodes.planner import plan_steps 
from nodes.synthesizer import synthesize_answer 
from nodes.Excuter import execute_plan

def create_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("planner", plan_steps)
    workflow.add_node("executor", execute_plan)
    workflow.add_node("synthesizer", synthesize_answer)

    workflow.add_edge("planner", "executor")
    workflow.add_edge("executor", "synthesizer")
    workflow.add_edge("synthesizer", END) 

    workflow.set_entry_point("planner")

    return workflow.compile()

agent_app = create_graph()