"""Routing functions that decide which LangGraph node executes next."""


from typing import Literal
from app.agent.state.state import AgentState




MAX_RETRIES = 2  # Stop regeneration after two rewrite attempts.




def route_start(
    state: AgentState
) -> Literal["generate", "regenerate"]:
    """Choose the workflow entry node based on request mode."""


    # Regeneration requests should edit existing email rather than create a new one.
    if state["mode"] == "regenerate":
        return "regenerate"


    # All other requests start with a fresh email generation.
    return "generate"




def route_validation(
    state: AgentState
) -> Literal["regenerate", "end"]:
    """Decide whether to retry, or stop the workflow after validation."""


    # Valid emails require no further rewriting.
    if state["validation_status"] == "PASS":
        return "end"


    # Prevent unlimited retries once the configured retry limit is reached.
    if state["regeneration_count"] >= MAX_RETRIES:
        return "end"


    # Only retry when the validator supplied at least one concrete action.
    if state["recommended_actions"]:
        return "regenerate"


    # Stop safely if no corrective action is available.
    return "end"



