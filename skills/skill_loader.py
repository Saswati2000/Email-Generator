"""Load and validate Markdown skill instructions for agent nodes."""


from pathlib import Path  # File-system path support for locating skill files.




# Directory that contains all Markdown skill instruction files.
SKILLS_DIR = Path(__file__).resolve().parent




def load_skill(skill_name: str) -> str:
    """Validate and return the Markdown instructions for one supported skill."""


    # Map stable skill identifiers to the actual Markdown filenames.
    skill_files = {
        "email_generator": "generation_skill.md",
        "email_validator": "validation_skill.md",
        "email_regenerator": "regeneration_skill.md"
    }


    # Reject unknown skill names before attempting file access.
    if skill_name not in skill_files:
        raise ValueError(f"Unknown skill: {skill_name}")


    # Build the complete path to the selected skill Markdown file.
    skill_path = SKILLS_DIR / skill_files[skill_name]


    # Fail clearly if the selected skill file is missing.
    if not skill_path.is_file():
        raise FileNotFoundError(f"Skill file not found: {skill_path}")


    # Read the complete skill instructions using UTF-8 text encoding.
    skill_text = skill_path.read_text(encoding="utf-8")


    # Reject empty skill files so prompts never receive incomplete instructions.
    if not skill_text.strip():
        raise ValueError(f"Skill file is empty: {skill_path}")


    # Require YAML frontmatter in the Markdown skill file.
    if not skill_text.startswith("---"):
        raise ValueError(f"Skill file must begin with YAML frontmatter: {skill_path}")


    # Return the complete Markdown skill text to the node prompt.
    return skill_text



