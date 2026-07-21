import json
import os
from typing import Any

from langchain_core.messages import AIMessage, ToolMessage
from tavily import TavilyClient


SUPPORTED_TOOL_NAMES = {
    "AnswerQuestion",
    "ReviseAnswer",
}


def get_tavily_client() -> TavilyClient:
    """Create a Tavily search client."""

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        raise ValueError(
            "TAVILY_API_KEY is missing. Add it to your .env file."
        )

    return TavilyClient(api_key=api_key)


def normalise_search_results(
    response: dict[str, Any],
) -> list[dict[str, str]]:
    """Keep only the fields needed by the language model."""

    normalised_results = []

    for result in response.get("results", []):
        normalised_results.append(
            {
                "title": result.get("title", ""),
                "url": result.get("url", ""),
                "content": result.get("content", ""),
            }
        )

    return normalised_results


def search_web(
    query: str,
    max_results: int = 3,
) -> list[dict[str, str]]:
    """Search the web for a single query."""

    client = get_tavily_client()

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=max_results,
        include_answer=False,
    )

    return normalise_search_results(response)


def execute_tool_calls(
    message: AIMessage,
) -> list[ToolMessage]:
    """Execute search queries contained in model tool calls."""

    tool_messages: list[ToolMessage] = []

    if not message.tool_calls:
        return tool_messages

    for tool_call in message.tool_calls:
        tool_name = tool_call.get("name", "")
        tool_call_id = tool_call.get("id", "")
        arguments = tool_call.get("args", {})

        if tool_name not in SUPPORTED_TOOL_NAMES:
            tool_messages.append(
                ToolMessage(
                    content=json.dumps(
                        {
                            "error": (
                                f"Unsupported tool call: {tool_name}"
                            )
                        }
                    ),
                    tool_call_id=tool_call_id,
                )
            )
            continue

        search_queries = arguments.get("search_queries", [])

        if not search_queries:
            tool_messages.append(
                ToolMessage(
                    content=json.dumps(
                        {
                            "warning": (
                                "No search queries were provided."
                            )
                        }
                    ),
                    tool_call_id=tool_call_id,
                )
            )
            continue

        query_results: dict[str, Any] = {}

        for query in search_queries[:3]:
            try:
                query_results[query] = search_web(
                    query=query,
                    max_results=3,
                )
            except Exception as error:
                query_results[query] = {
                    "error": str(error),
                }

        tool_messages.append(
            ToolMessage(
                content=json.dumps(
                    {
                        "search_results": query_results,
                        "source_policy": (
                            "Reference only URLs included in these results."
                        ),
                    },
                    ensure_ascii=False,
                ),
                tool_call_id=tool_call_id,
            )
        )

    return tool_messages