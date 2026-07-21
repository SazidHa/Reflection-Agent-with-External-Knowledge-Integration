from typing import Annotated, TypedDict

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """State shared by nodes in the LangGraph workflow."""

    messages: Annotated[list[BaseMessage], add_messages]
    iteration: int
    max_iterations: int