import pytest

from src.agent import run_agent


def test_empty_question_is_rejected():
    with pytest.raises(
        ValueError,
        match="The question cannot be empty",
    ):
        run_agent("")


def test_whitespace_question_is_rejected():
    with pytest.raises(
        ValueError,
        match="The question cannot be empty",
    ):
        run_agent("   ")


def test_invalid_iterations_are_rejected():
    with pytest.raises(
        ValueError,
        match="max_iterations must be at least 1",
    ):
        run_agent(
            question="What is a balanced breakfast?",
            max_iterations=0,
        )