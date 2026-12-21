"""Define Pydantic models for API validation and serialized responses."""


from pydantic import BaseModel, Field  # Pydantic base model and field constraints.




class GenerateEmailRequest(BaseModel):
    """Input required when generating a new email."""


    # Reject blank generation requests by requiring at least one character.
    user_request: str = Field(min_length=1)




class RegenerateEmailRequest(BaseModel):
    """Input required when improving an existing email."""


    user_request: str = Field(min_length=1)
    generated_email: str = Field(min_length=1)
    user_feedback: str = ""  # Optional feedback from the end user.




class ValidateEmailRequest(BaseModel):
    """Input required for a standalone email validation operation."""


    user_request: str = Field(min_length=1)
    generated_email: str = Field(min_length=1)




class ValidationResponse(BaseModel):
    """Structured response returned after validating an email."""


    validation_status: str
    recommended_actions: list[str]




class EmailResponse(BaseModel):
    """Structured response returned after generation or regeneration."""


    generated_email: str
    validation_status: str
    recommended_actions: list[str]
    regeneration_count: int



