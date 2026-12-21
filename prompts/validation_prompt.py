"""Chat prompt template for skill-driven email validation."""


from langchain_core.prompts import ChatPromptTemplate  # Prompt template builder.




# Define validation rules and provide placeholders for runtime workflow values.
validation_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an email quality validator.


        Follow every instruction in this Email Validator skill:


        {skill_instructions}


        Compare the generated email with the original request.
        Return PASS only when all mandatory segments and requirements are satisfied.
        Return FAIL with specific, actionable recommendations when improvements are needed.
        Do not invent missing requirements or unsupported information.
        """
    ),
    (
        "human",
        """
        Original request:
        {user_request}


        Generated email:
        {generated_email}
        """
    )
])


