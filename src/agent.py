from typing import Any

from langchain_core.messages import AIMessage, HumanMessage

from src.graph import build_graph


def extract_tool_arguments(
    message: AIMessage,
) -> dict[str, Any]:
    """Extract structured arguments from an AI tool call."""

    if not message.tool_calls:
        raise ValueError(
            "The AI response does not contain a structured tool call."
        )

    return message.tool_calls[0].get("args", {})


def extract_initial_answer(
    messages: list,
) -> dict[str, Any]:
    """Extract the first structured answer."""

    for message in messages:
        if isinstance(message, AIMessage) and message.tool_calls:
            arguments = extract_tool_arguments(message)

            if "answer" in arguments:
                return arguments

    raise ValueError("No initial structured answer was found.")


def extract_final_answer(
    messages: list,
) -> dict[str, Any]:
    """Extract the latest structured answer."""

    for message in reversed(messages):
        if isinstance(message, AIMessage) and message.tool_calls:
            arguments = extract_tool_arguments(message)

            if "answer" in arguments:
                return arguments

    raise ValueError("No final structured answer was found.")


def run_agent(
    question: str,
    max_iterations: int = 2,
) -> dict[str, Any]:
    """Run the evidence-grounded reflection agent."""

    if not question.strip():
        raise ValueError("The question cannot be empty.")

    if max_iterations < 1:
        raise ValueError(
            "max_iterations must be at least 1."
        )

    graph = build_graph()

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=question.strip())
            ],
            "iteration": 0,
            "max_iterations": max_iterations,
        }
    )

    initial_answer = extract_initial_answer(
        result["messages"]
    )

    final_answer = extract_final_answer(
        result["messages"]
    )

    return {
        "initial": initial_answer,
        "final": final_answer,
        "iterations": result["iteration"],
        "messages": result["messages"],
    }