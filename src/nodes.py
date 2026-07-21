from collections.abc import Callable

from langchain_core.messages import AIMessage
from langchain_core.runnables import Runnable

from src.state import AgentState
from src.tools import execute_tool_calls


def create_response_node(
    initial_chain: Runnable,
) -> Callable[[AgentState], dict]:
    """Create the initial-response node."""

    def respond(state: AgentState) -> dict:
        response = initial_chain.invoke(
            {"messages": state["messages"]}
        )

        return {
            "messages": [response],
            "iteration": 0,
        }

    return respond


def execute_tools_node(state: AgentState) -> dict:
    """Execute queries from the most recent AI tool call."""

    last_message = state["messages"][-1]

    if not isinstance(last_message, AIMessage):
        raise TypeError(
            "The execute_tools node expected the last message "
            "to be an AIMessage."
        )

    tool_messages = execute_tool_calls(last_message)

    if not tool_messages:
        raise ValueError(
            "The model did not return a supported structured tool call."
        )

    return {"messages": tool_messages}


def create_revision_node(
    revision_chain: Runnable,
) -> Callable[[AgentState], dict]:
    """Create the answer-revision node."""

    def revise(state: AgentState) -> dict:
        response = revision_chain.invoke(
            {"messages": state["messages"]}
        )

        return {
            "messages": [response],
            "iteration": state.get("iteration", 0) + 1,
        }

    return revise