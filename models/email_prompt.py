"""Define an optional reusable chat prompt template for email generation."""


from langchain_core.prompts import ChatPromptTemplate  # Prompt construction support.




# Define system instructions and the human request placeholder together.
email_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a professional email writing assistant.


        Your responsibilities:
        - Generate professional emails.
        - Use simple and clear English.
        - Maintain a polite tone.
        - Return a complete email with subject and body.
        """
    ),
    (
        "human",
        "Generate an email based on this request: {user_request}"  # Runtime placeholder.
    )
])





