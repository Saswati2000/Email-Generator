"""Construct and compile the LangGraph email-generation workflow."""


from langgraph.graph import StateGraph, START, END  # Graph and entry/exit constants.


from app.agent.state import AgentState  # Shared workflow state type.


# Import the separate node implementations for each workflow responsibility.
from app.agent.nodes.email_generator_node import generation_node
from app.agent.nodes.email_validator_node import validation_node
from app.agent.nodes.email_regenerator_node import regeneration_node


# Import functions that decide where workflow execution should go next.
from app.agent.edges import (
    route_start,
    route_validation
)




# Create a state graph with AgentState passed between each node.
workflow = StateGraph(AgentState)




# Register every executable step under a unique graph name.
workflow.add_node("generate", generation_node)
workflow.add_node("validate", validation_node)
workflow.add_node("regenerate", regeneration_node)




# Route the initial START state to generation or regeneration.
workflow.add_conditional_edges(
    START,
    route_start,
    {
        "generate": "generate",
        "regenerate": "regenerate"
    }
)




# A newly generated email is always validated before the workflow continues.
workflow.add_edge("generate", "validate")


# A rewritten email is also sent to validation for a quality check.
workflow.add_edge("regenerate", "validate")




# After validation, either retry regeneration or finish the workflow.
workflow.add_conditional_edges(
    "validate",
    route_validation,
    {
        "regenerate": "regenerate",
        "end": END
    }
)




# Compile the graph once so FastAPI routes can reuse the executable agent.
email_agent = workflow.compile()


