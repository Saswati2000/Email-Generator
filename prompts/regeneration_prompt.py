"""Chat prompt template for skill-driven structured email regeneration."""


from langchain_core.prompts import ChatPromptTemplate  # Prompt template builder.




# Define rewrite instructions and placeholders for every regeneration scenario.
regeneration_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an email regeneration agent.


        Follow every instruction in this Email Regenerator skill:


        {skill_instructions}


        Preserve the original email purpose and all facts supported by the request.
        Preserve every mandatory segment and its required order.
        Apply validation recommendations and user feedback when supplied.
        Do not invent information or unsupported claims.
        Return only the complete regenerated structured email.
        """
    ),
    (
        "human",
        """
        Original request:
        {user_request}


        Previous email:
        {generated_email}


        Validation recommendations:
        {recommended_actions}


        User feedback:
        {user_feedback}
        """
    )
])



