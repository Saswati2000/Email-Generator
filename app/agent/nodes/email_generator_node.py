"""LangGraph node that generates a structured email from skill instructions."""


from app.agent.state import AgentState  # Shared typed state for the workflow.
from app.llm.models import llm  # Shared configured language model.
from prompts.generation_prompt import generation_prompt  # Generation prompt template.
from skills.skill_loader import load_skill  # Markdown skill instruction loader.




def generation_node(state: AgentState):
    """Generate an email and return only the state field that changed."""


    # Load the full Email Generator skill from its Markdown file.
    skill = load_skill("email_generator")


    # Combine the prompt template with the configured language model.
    chain = generation_prompt | llm


    # Fill prompt placeholders with the skill and user's original request.
    response = chain.invoke({
        "skill_instructions": skill,
        "user_request": state["user_request"]
    })


    # LangGraph merges this generated text into the shared AgentState.
    return {
        "generated_email": response.content
    }



