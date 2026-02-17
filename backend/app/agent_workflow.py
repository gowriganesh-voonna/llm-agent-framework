from langgraph.graph import StateGraph, END

from .models import  AgentState
from .agents.planner_agent import planning_agent
from .agents.response_agent import responder_agent
from .agents.web_scrapping_agent import web_scrapping_agent
from .agents.raw_context_processing_agent import process_raw_context_agent

from langgraph.checkpoint.memory import MemorySaver
from .utiles.logger import get_logger


logger = get_logger(__name__)

async def input_node(state: AgentState) -> AgentState:


    logger.info(f"Input node received question: {state['question']}")
    # Initialize the state with the received question and an empty plan and answer
    state["steps"] = ["Received question"]

    return state

async def route_after_planner(state: AgentState):
    if state.get("requires_web_search"):
        return "web_scrapping"
    return "responder"


def build_graph():

    
    logger.info("Building the workflow graph")
    workflow = StateGraph(AgentState)
    
    logger.info("Adding nodes to the graph")
    workflow.add_node("input", input_node)
    workflow.add_node("planner", planning_agent)
    workflow.add_node("web_scrapping", web_scrapping_agent)
    workflow.add_node("raw_context_processing", process_raw_context_agent)
    workflow.add_node("responder", responder_agent)

    # Entry point
    logger.info("Setting entry point and edges for the graph")
    workflow.set_entry_point("input")

    workflow.add_edge("input", "planner")
    workflow.add_conditional_edges(
        "planner",
        route_after_planner,{ "web_scrapping": "web_scrapping", "responder": "responder",},
    )


    workflow.add_edge("web_scrapping", "raw_context_processing")
    workflow.add_edge("raw_context_processing", "responder")
    workflow.add_edge("responder", END)


    # Initialize in-memory memory for the workflow
    #memory = MemorySaver()
    #graph = workflow.compile(checkpointer=memory)

    return workflow.compile()

graph = build_graph()



