import pytest
from pydantic import ValidationError

from src.schemas import (
    AnswerQuestion,
    Reflection,
    ReviseAnswer,
)


def create_reflection() -> Reflection:
    return Reflection(
        strengths="The response is clear.",
        missing="More supporting evidence is needed.",
        superfluous="No unnecessary information.",
        safety_concerns="No major safety concerns.",
    )


def test_answer_question_schema():
    response = AnswerQuestion(
        answer="A balanced sample answer.",
        reflection=create_reflection(),
        search_queries=["healthy breakfast guidelines"],
    )

    assert response.answer == "A balanced sample answer."
    assert len(response.search_queries) == 1


def test_search_query_limit():
    with pytest.raises(ValidationError):
        AnswerQuestion(
            answer="Sample answer.",
            reflection=create_reflection(),
            search_queries=[
                "query one",
                "query two",
                "query three",
                "query four",
            ],
        )


def test_revision_accepts_valid_url():
    response = ReviseAnswer(
        answer="A revised answer.",
        reflection=create_reflection(),
        search_queries=["medical nutrition guidance"],
        references=["https://www.example.com/guidance"],
    )

    assert len(response.references) == 1


def test_revision_rejects_invalid_url():
    with pytest.raises(ValidationError):
        ReviseAnswer(
            answer="A revised answer.",
            reflection=create_reflection(),
            search_queries=["medical nutrition guidance"],
            references=["not-a-valid-url"],
        )