"""Define the typed data shared by all LangGraph agent nodes."""


from typing import TypedDict, Literal  # Structured dictionary and mode literals.




class AgentState(TypedDict):
    """State that flows through generation, validation, and regeneration."""


    user_request: str  # The user's original email-writing instructions.


    generated_email: str  # Current email produced by the agent.


    validation_status: str  # Most recent validator result: PASS or FAIL.


    recommended_actions: list[str]  # Corrections suggested by validation.


    regeneration_count: int  # Number of times the email has been rewritten.


    user_feedback: str  # Optional feedback supplied by the user.


    mode: Literal["generate", "regenerate"]  # Workflow entry behavior.



