from typing import Literal

from langgraph.graph import END, START, StateGraph

from src.config import get_llm
from src.nodes import (
    create_response_node,
    create_revision_node,
    execute_tools_node,
)
from src.prompts import initial_prompt, revision_prompt
from src.schemas import AnswerQuestion, ReviseAnswer
from src.state import AgentState


def route_after_revision(
    state: AgentState,
) -> Literal["execute_tools", "__end__"]:
    """Continue researching or finish the workflow."""

    current_iteration = state.get("iteration", 0)
    maximum_iterations = state.get("max_iterations", 2)

    if current_iteration >= maximum_iterations:
        return END

    return "execute_tools"


def build_graph():
    """Build and compile the reflection workflow."""

    llm = get_llm()

    initial_chain = initial_prompt | llm.bind_tools(
        tools=[AnswerQuestion],
        tool_choice="AnswerQuestion",
    )

    revision_chain = revision_prompt | llm.bind_tools(
        tools=[ReviseAnswer],
        tool_choice="ReviseAnswer",
    )

    builder = StateGraph(AgentState)

    builder.add_node(
        "respond",
        create_response_node(initial_chain),
    )

    builder.add_node(
        "execute_tools",
        execute_tools_node,
    )

    builder.add_node(
        "revise",
        create_revision_node(revision_chain),
    )

    builder.add_edge(START, "respond")
    builder.add_edge("respond", "execute_tools")
    builder.add_edge("execute_tools", "revise")

    builder.add_conditional_edges(
        "revise",
        route_after_revision,
        {
            "execute_tools": "execute_tools",
            END: END,
        },
    )

    return builder.compile()