import argparse
import json
from typing import Any

from src.agent import run_agent


def create_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""

    parser = argparse.ArgumentParser(
        description=(
            "Run an evidence-grounded reflection agent."
        )
    )

    parser.add_argument(
        "--question",
        type=str,
        required=True,
        help="Question for the agent.",
    )

    parser.add_argument(
        "--iterations",
        type=int,
        default=2,
        help="Number of revision iterations.",
    )

    return parser


def print_section(
    title: str,
    content: Any,
) -> None:
    """Print a formatted output section."""

    print(f"\n{title}")
    print("-" * len(title))

    if isinstance(content, (dict, list)):
        print(
            json.dumps(
                content,
                indent=2,
                ensure_ascii=False,
                default=str,
            )
        )
    else:
        print(content)


def main() -> None:
    """Run the command-line application."""

    parser = create_parser()
    arguments = parser.parse_args()

    try:
        result = run_agent(
            question=arguments.question,
            max_iterations=arguments.iterations,
        )
    except Exception as error:
        print(f"\nAgent execution failed: {error}")
        raise SystemExit(1) from error

    print_section(
        "Initial Answer",
        result["initial"]["answer"],
    )

    print_section(
        "Initial Reflection",
        result["initial"].get("reflection", {}),
    )

    print_section(
        "Final Revised Answer",
        result["final"]["answer"],
    )

    print_section(
        "Final Reflection",
        result["final"].get("reflection", {}),
    )

    print_section(
        "References",
        result["final"].get("references", []),
    )

    print_section(
        "Completed Iterations",
        result["iterations"],
    )


if __name__ == "__main__":
    main()