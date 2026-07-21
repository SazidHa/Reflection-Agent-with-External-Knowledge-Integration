# Evidence-Grounded Reflection Agent

An iterative research and reflection agent built with LangGraph, OpenAI,
Pydantic, and Tavily.

The agent generates an initial answer, reflects on its limitations, performs
targeted web searches, and revises the answer using retrieved evidence.

## Features

- Structured OpenAI tool calling
- Pydantic response validation
- LangGraph state management
- Automated reflection and revision
- Tavily web research
- Configurable iteration limits
- Source-aware answer generation
- Medical-information safety guardrails
- Environment-based credential management
- Automated unit tests

## Workflow

```mermaid
flowchart TD
    A["User question"] --> B["Initial answer"]
    B --> C["Execute searches"]
    C --> D["Revise and reflect"]
    D -->|"More iterations"| C
    D -->|"Limit reached"| E["Final answer"]
```

## Project Structure

```text
langgraph-health-reflection-agent/
├── src/
│   ├── __init__.py
│   ├── agent.py
│   ├── config.py
│   ├── graph.py
│   ├── nodes.py
│   ├── prompts.py
│   ├── schemas.py
│   ├── state.py
│   └── tools.py
├── tests/
│   ├── __init__.py
│   ├── test_agent.py
│   ├── test_routing.py
│   └── test_schemas.py
├── .env.example
├── .gitignore
├── LICENSE
├── main.py
├── README.md
└── requirements.txt
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/langgraph-health-reflection-agent.git
cd langgraph-health-reflection-agent
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Add your OpenAI and Tavily API keys to `.env`:

```text
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
OPENAI_MODEL=gpt-4.1-nano
```

Never commit the `.env` file.

## Running the Agent

Windows PowerShell:

```powershell
python main.py --question "I have pre-diabetes and heart issues. What breakfast foods should I eat and avoid?" --iterations 2
```

Linux or macOS:

```bash
python main.py \
  --question "I have pre-diabetes and heart issues. What breakfast foods should I eat and avoid?" \
  --iterations 2
```

## Running Tests

```bash
pytest -v
```

## Example Process

The agent:

1. Generates an initial structured answer.
2. Identifies strengths, missing evidence, unnecessary content, and safety
   concerns.
3. Creates focused research queries.
4. Searches for relevant supporting information.
5. Revises the answer using the search results.
6. Repeats the research-and-revision process until the iteration limit is
   reached.
7. Returns the final answer, reflection, and references.

## Safety Scope

This project provides general health information for educational purposes.
It does not diagnose medical conditions, prescribe treatment, or replace
advice from qualified healthcare professionals.

Search-based output may still contain errors. Users should verify important
health information with authoritative sources and qualified professionals.

## Future Improvements

- Rank sources by authority and relevance
- Restrict searches to trusted medical domains
- Add LangSmith tracing and evaluation
- Add a Streamlit interface
- Add hallucination and citation checks
- Add human approval before finalisation
- Add asynchronous parallel searches
- Add persistent checkpointing
- Add integration tests with mocked model responses

## Attribution

This project was inspired by an educational reflection-agent lab. It was
redesigned with modular architecture, `StateGraph`, structured schemas,
explicit iteration management, evidence retrieval, error handling, tests,
and health-information safety controls.

## License

This project is licensed under the MIT License.