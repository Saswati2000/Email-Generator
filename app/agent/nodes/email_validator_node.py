"""LangGraph node that validates a generated email against the validator skill."""


from typing import Literal  # Restrict validation status values to PASS or FAIL.


from pydantic import BaseModel, Field  # Structured model for the LLM response.


from app.agent.state import AgentState  # Shared typed workflow state.
from app.llm.models import llm  # Shared configured language model.
from prompts.validation_prompt import validation_prompt  # Validation prompt template.
from skills.skill_loader import load_skill  # Markdown skill instruction loader.




class ValidationResult(BaseModel):
    """Schema that forces the validator model to return structured data."""


    # Store PASS or FAIL as the exact validation status.
    status: Literal["PASS", "FAIL"]


    # Default to an empty list when no recommendations are supplied.
    recommended_actions: list[str] = Field(default_factory=list)




def validation_node(state: AgentState):
    """Validate the current email and return status and corrective actions."""


    # Load the Markdown instructions for email validation.
    skill = load_skill("email_validator")


    # Instruct the model to produce an instance of ValidationResult.
    structured_llm = llm.with_structured_output(ValidationResult)


    # Connect validation instructions to the structured language model.
    chain = validation_prompt | structured_llm


    # Supply all values required by the validation prompt placeholders.
    result = chain.invoke({
        "skill_instructions": skill,
        "user_request": state["user_request"],
        "generated_email": state["generated_email"]
    })


    # Passing emails do not need corrective actions.
    if result.status == "PASS":
        result.recommended_actions = []


    # Failed emails should always contain at least one fallback action.
    elif not result.recommended_actions:
        result.recommended_actions = [
            "Review the email against the original request and the required segments."
        ]


    # LangGraph merges validation values into the shared workflow state.
    return {
        "validation_status": result.status,
        "recommended_actions": result.recommended_actions
    }

