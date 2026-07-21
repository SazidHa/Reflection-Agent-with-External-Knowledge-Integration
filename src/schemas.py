from pydantic import BaseModel, Field, HttpUrl


class Reflection(BaseModel):
    """Structured critique of an answer."""

    strengths: str = Field(
        description="What the answer does well."
    )

    missing: str = Field(
        description="Important information or evidence that is missing."
    )

    superfluous: str = Field(
        description="Information that is unnecessary, repetitive, or unclear."
    )

    safety_concerns: str = Field(
        description=(
            "Potential medical-safety concerns, unsupported claims, "
            "or misleading recommendations."
        )
    )


class AnswerQuestion(BaseModel):
    """Structured output for the initial response."""

    answer: str = Field(
        description=(
            "A clear, balanced, and evidence-aware response to the question."
        )
    )

    reflection: Reflection = Field(
        description="A critical self-assessment of the response."
    )

    search_queries: list[str] = Field(
        min_length=1,
        max_length=3,
        description=(
            "One to three focused queries for finding reliable evidence."
        ),
    )


class ReviseAnswer(AnswerQuestion):
    """Structured output for a revised answer."""

    references: list[HttpUrl] = Field(
        default_factory=list,
        description=(
            "URLs taken only from the supplied search results and used "
            "to support the revised answer."
        ),
    )