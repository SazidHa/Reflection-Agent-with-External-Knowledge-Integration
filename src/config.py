import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


def validate_environment() -> None:
    """Check whether the required API keys are configured."""

    required_variables = [
        "OPENAI_API_KEY",
        "TAVILY_API_KEY",
    ]

    missing_variables = [
        variable
        for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing_variables:
        variables = ", ".join(missing_variables)

        raise ValueError(
            f"Missing required environment variables: {variables}. "
            "Add them to your .env file."
        )


def get_llm() -> ChatOpenAI:
    """Create the OpenAI chat model."""

    validate_environment()

    model_name = os.getenv(
        "OPENAI_MODEL",
        "gpt-4.1-nano",
    )

    return ChatOpenAI(
        model=model_name,
        temperature=0.2,
        max_retries=3,
        timeout=60,
    )