"""Chat prompt template for skill-driven structured email generation."""


from langchain_core.prompts import ChatPromptTemplate  # Prompt template builder.




# Define the system role and human request as one LangChain chat prompt.
generation_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an email generation agent.


        Follow every instruction in this Email Generator skill:


        {skill_instructions}


        Preserve the required mandatory segments and their defined order.
        Do not invent facts or unsupported information.
        Return only the complete structured email.
        """
    ),
    (
        "human",
        """
        Generate a structured professional email based on this request:


        {user_request}
        """
    )
])



