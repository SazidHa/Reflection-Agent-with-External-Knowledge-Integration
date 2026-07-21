from langchain_core.messages import HumanMessage
from langgraph.graph import END

from src.graph import route_after_revision


def create_state(
    iteration: int,
    max_iterations: int,
):
    return {
        "messages": [
            HumanMessage(content="Test question")
        ],
        "iteration": iteration,
        "max_iterations": max_iterations,
    }


def test_routing_continues():
    state = create_state(
        iteration=1,
        max_iterations=2,
    )

    assert route_after_revision(state) == "execute_tools"


def test_routing_stops():
    state = create_state(
        iteration=2,
        max_iterations=2,
    )

    assert route_after_revision(state) == END