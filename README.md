# AI Utility Agent ADK

AI Utility Agent ADK is a local multi-agent assistant built with Google ADK, Gemini, and MCP. It routes every request to focused specialist agents for research, coding, reasoning, validation, and read-only guidance, then uses a final validation layer to improve factual accuracy and reduce hallucinations.

The project is designed as a practical utility-agent architecture: modular tools, clear agent responsibilities, Google Search grounded research, and a CLI runner that makes the system easy to test locally.

## What It Does

- Routes user queries to specialist agents instead of using one generic prompt.
- Uses Google Search grounding for current, source-backed research.
- Validates calculations, reasoning, code outputs, and factual claims.
- Uses MCP over stdio to expose Python tools cleanly to ADK agents.
- Runs locally as a simple CLI assistant.

## Architecture

```text
User
  |
  v
research_orchestrator
  |
  |-- web_research_agent  -> current web-grounded research
  |-- coding_agent        -> code generation and debugging
  |-- reasoning_agent     -> logic, decisions, assumptions, alternatives
  |-- ask_agent           -> read-only explanations and guidance
  |
  v
validation_agent          -> final correctness and factuality check
  |
  v
Final answer
```

The orchestrator routes the request to the relevant specialist agent first. For normal multi-agent flows, the validation agent is used as a final quality-control step before the user receives the final answer.

## Agents

| Agent | Responsibility |
| --- | --- |
| `research_orchestrator` | Routes user queries, combines specialist outputs, and applies final validation. |
| `web_research_agent` | Finds current, source-backed information using Google Search grounding. |
| `validation_agent` | Checks calculations, reasoning, code quality, consistency, and factual claims. |
| `coding_agent` | Generates code, debugs code, and explains coding solutions. |
| `reasoning_agent` | Solves logic problems, compares options, challenges assumptions, and presents alternatives. |
| `ask_agent` | Answers read-only questions about code, architecture, debugging, and concepts. |

## MCP Tool Mapping

| Agent | Tools |
| --- | --- |
| `web_research_agent` | `web_research_company_tool`, `web_search_recent_updates_tool` |
| `validation_agent` | `verify_calculation_tool`, `review_output_quality_tool`, `validate_factual_output_tool` |
| `coding_agent` | `generate_code_solution_tool`, `debug_code_solution_tool` |
| `reasoning_agent` | `solve_logic_problem_tool`, `analyze_decision_options_tool`, `challenge_assumptions_tool`, `present_alternative_viewpoints_tool` |
| `ask_agent` | `answer_question_tool`, `explain_code_concept_tool`, `debug_guidance_tool` |

## Project Structure

```text
ai-utility-agent-adk/
  agents/
    agent.py              # ADK agent definitions and orchestration
  tools/
    ask_tools.py          # Read-only Q&A and explanations
    coding_tools.py       # Coding and debugging tools
    reasoning_tools.py    # Logic, decision, and assumption tools
    validation_tools.py   # Calculation, quality, and factual validation
    web_research_tools.py # Google Search grounded research tools
  llm.py                  # Gemini client, retry config, grounding helpers
  main.py                 # Local CLI runner
  mcp_server.py           # FastMCP tool server
  requirements.txt
  .env.example
```

## Setup

1. Create and activate a virtual environment.

```bash
python -m venv .venv
.venv\Scripts\activate
```

On macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Create a local `.env` file.

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

4. Add your Gemini API key to `.env`.

```env
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_GENAI_USE_VERTEXAI=FALSE
MODEL=gemini-flash-latest
```

For higher factual accuracy, use a stronger Gemini model if your account supports it.

## Run

```bash
python main.py
```

Then enter queries in the terminal. Type `exit` or `quit` to stop.

## Example Queries

- `What are the latest updates about OpenAI?`
- `Verify whether 18% GST on 12500 is 2250.`
- `Review this answer for factual accuracy.`
- `Write Python code for binary search.`
- `Debug this JavaScript loop issue.`
- `Which option is better and why? Challenge my assumptions too.`

## Accuracy Notes

- Web research and factual validation use Google Search grounding.
- Important current facts should be backed by source links where grounding metadata is available.
- The model temperature is kept low for more deterministic answers.
- The validation agent can still miss issues, so high-stakes medical, legal, financial, or compliance answers should be independently verified.

## GitHub Safety

Do not commit these files:

- `.env`
- `.adk/`
- `__pycache__/`
- `*.pyc`
- local database/session files

`.env.example` is safe to commit because it contains placeholders only.
