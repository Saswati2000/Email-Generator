"""Define the HTTP API endpoints for email generation, validation, and regeneration."""


from fastapi import APIRouter, HTTPException  # Routing and HTTP error support.


from app.agent.graph import email_agent  # Compiled LangGraph workflow.
from app.agent.nodes.email_validator_node import validation_node  # Direct validator node.


from models.schemas import (  # Request and response validation models.
    GenerateEmailRequest,
    RegenerateEmailRequest,
    ValidateEmailRequest,
    ValidationResponse,
    EmailResponse
)




# Create a router so endpoints can be included by the main application.
router = APIRouter()




def public_provider_error(exc: Exception) -> str:
    """Convert an external-provider exception into a safe UI-friendly message."""


    # Inspect nested exception properties when HTTP libraries wrap provider errors.
    status_code = getattr(exc, "status_code", None)


    # Read exception names and text only for error classification.
    message = str(exc).lower()
    exception_name = type(exc).__name__.lower()


    # Prioritize network, proxy, certificate, firewall, and Zscaler failures.
    if (
        "certificate" in message
        or "ssl" in message
        or "connection" in message
        or "connecterror" in message
        or "api connection" in message
        or "zscaler" in message
        or "timed out" in message
        or "10054" in message
        or "blocked" in message
        or exception_name in {"apiconnectionerror", "connecterror", "readerror"}
    ):
        return "Unable to connect to Groq. Check internet access, proxy, firewall, or Zscaler access for api.groq.com."


    # Report invalid or expired provider credentials without exposing the key.
    if status_code == 401 or "401" in message or "authentication" in message or "invalid api key" in message:
        return "Groq rejected the API key. Check GROQ_API_KEY or OPENAI_API_KEY."


    # Only report a model/request problem when the provider actually returns 400 or 404.
    if status_code in {400, 404}:
        return "Groq rejected the model request. Check that GROQ_MODEL or OPENAI_MODEL is available to your Groq account."


    # Report provider throttling separately from model configuration.
    if status_code == 429 or "429" in message or "rate limit" in message:
        return "Groq rate limit reached. Wait briefly and try again."


    # Keep a simple fallback for unexpected provider failures.
    return "Email generation failed because the external email service is unavailable."




def initial_state(
    user_request,
    generated_email="",
    user_feedback="",
    mode="generate"
):
    """Create the initial shared state passed into the LangGraph workflow."""


    return {
        "user_request": user_request,
        "generated_email": generated_email,
        "validation_status": "",
        "recommended_actions": [],
        "regeneration_count": 0,
        "user_feedback": user_feedback,
        "mode": mode
    }




# Generate a new email and validate it through the complete agent workflow.
@router.post("/generate-email", response_model=EmailResponse)
def generate_email_api(request: GenerateEmailRequest):


    try:
        # Start from a fresh state for a normal generation request.
        state = initial_state(request.user_request)


        # Execute the LangGraph nodes for generation and validation.
        result = email_agent.invoke(state)


        # Convert the workflow result into the public API response model.
        return EmailResponse(
            generated_email=result["generated_email"],
            validation_status=result["validation_status"],
            recommended_actions=result["recommended_actions"],
            regeneration_count=result["regeneration_count"]
        )


    except Exception as exc:
        # Return a safe provider-specific explanation to the browser demo.
        raise HTTPException(
            status_code=503,
            detail=public_provider_error(exc)
        ) from exc




# Validate an email independently through the validator LangGraph node.
@router.post("/validate-email", response_model=ValidationResponse)
def validate_email_api(request: ValidateEmailRequest):


    try:
        # Build the state required by the validation node.
        state = initial_state(
            user_request=request.user_request,
            generated_email=request.generated_email
        )


        # Execute the validator node directly, without a standalone skill module.
        result = validation_node(state)


        return ValidationResponse(
            validation_status=result["validation_status"],
            recommended_actions=result["recommended_actions"]
        )


    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=public_provider_error(exc)
        ) from exc




# Regenerate an existing email using user feedback and/or validator recommendations.
@router.post("/regenerate-email", response_model=EmailResponse)
def regenerate_email_api(request: RegenerateEmailRequest):


    try:
        # Seed the workflow with the previous email and requested regeneration mode.
        state = initial_state(
            user_request=request.user_request,
            generated_email=request.generated_email,
            user_feedback=request.user_feedback,
            mode="regenerate"
        )


        result = email_agent.invoke(state)


        return EmailResponse(
            generated_email=result["generated_email"],
            validation_status=result["validation_status"],
            recommended_actions=result["recommended_actions"],
            regeneration_count=result["regeneration_count"]
        )


    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=public_provider_error(exc)
        ) from exc



