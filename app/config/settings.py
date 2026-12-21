"""Load application configuration from environment variables and a .env file."""


from pydantic import AliasChoices, Field  # Alias and field support for settings validation.
from pydantic_settings import BaseSettings, SettingsConfigDict  # Typed settings support.




class Settings(BaseSettings):
    """Define required and optional settings for the application."""


    # Accept GROQ_API_KEY first, while supporting the existing OPENAI_API_KEY name.
    GROQ_API_KEY: str = Field(
        validation_alias=AliasChoices("GROQ_API_KEY", "OPENAI_API_KEY")
    )


    # Accept GROQ_MODEL first, while supporting the existing OPENAI_MODEL name.
    GROQ_MODEL: str = Field(
        default="openai/gpt-oss-20b",
        validation_alias=AliasChoices("GROQ_MODEL", "OPENAI_MODEL")
    )


    model_config = SettingsConfigDict(
        env_file=".env",  # Read variable values from a local .env file.
        extra="ignore",   # Ignore unrelated environment variables.
        env_prefix="",    # Do not prepend a prefix to environment variable names.
    )




# Create one shared settings object for use throughout the project.
settings = Settings()

