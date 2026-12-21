"""LangGraph node that regenerates an email using Markdown skill instructions."""


from app.agent.state import AgentState  # Shared typed workflow state.
from app.llm.models import llm  # Shared configured language model.
from prompts.regeneration_prompt import regeneration_prompt  # Regeneration prompt.
from skills.skill_loader import load_skill  # Markdown skill instruction loader.




def regeneration_node(state: AgentState):
    """Rewrite the email and increment the workflow regeneration counter."""


    # Load the Email Regenerator skill from Markdown before building the chain.
    skill = load_skill("email_regenerator")


    # Combine the skill-driven prompt template with the configured model.
    chain = regeneration_prompt | llm


    # Convert validator recommendations into newline-separated prompt text.
    recommended_actions = "\n".join(state["recommended_actions"])


    # Invoke the model with the original request and all regeneration inputs.
    response = chain.invoke({
        "skill_instructions": skill,
        "user_request": state["user_request"],
        "generated_email": state["generated_email"],
        "recommended_actions": recommended_actions,
        "user_feedback": state["user_feedback"]
    })


    # Store the new email, count this retry, and clear consumed user feedback.
    return {
        "generated_email": response.content,
        "regeneration_count": state["regeneration_count"] + 1,
        "user_feedback": ""
    }





