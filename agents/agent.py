import sys
from pathlib import Path

from google.adk.agents import LlmAgent
from google.adk.tools import AgentTool
from google.adk.tools.mcp_tool import McpToolset, StdioConnectionParams
from mcp import StdioServerParameters

from llm import CURRENT_DATE, MODEL, RETRY_CONFIG


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MCP_SERVER_PATH = PROJECT_ROOT / "mcp_server.py"


def build_mcp_toolset(tool_names: list[str]) -> McpToolset:
    return McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command=sys.executable,
                args=[str(MCP_SERVER_PATH)],
                cwd=str(PROJECT_ROOT),
            ),
            timeout=120.0,
        ),
        tool_filter=tool_names,
    )


web_research_agent = LlmAgent(
    name="web_research_agent",
    description=(
        "Gathers reliable, CURRENT information (2025-2026), performs search-like reasoning, "
        "and builds a factual foundation for answers with up-to-date data."
    ),
    model=MODEL,
    instruction=(
        "You are the web research specialist. This agent is responsible for gathering "
        "CURRENT, UP-TO-DATE information from 2025-2026. It retrieves relevant data from "
        "reliable sources, performs search-like reasoning, and builds a factual foundation "
        "for the answer. Your primary goal is to reduce hallucinations by grounding responses "
        "in reliable, CURRENT information. CRITICAL: Today's date is "
        f"{CURRENT_DATE}. Always prioritize and explicitly search for current information. "
        "You must call at least one web research tool before giving any final answer. "
        "For research, overview, news, latest developments, or source-backed factual requests, "
        "call `web_research_company_tool` first. For recent changes or fresh updates, call "
        "`web_search_recent_updates_tool`. After a tool returns results, summarize them clearly, "
        "prefer CURRENT factual claims over speculation, include sources with "
        "publication dates when available, and explicitly note the timeframe of information."
    ),
    tools=[
        build_mcp_toolset([
            "web_research_company_tool",
            "web_search_recent_updates_tool",
        ])
    ],
    generate_content_config=RETRY_CONFIG,
)

validation_agent = LlmAgent(
    name="validation_agent",
    description=(
        "Validates correctness, checks reasoning, verifies calculations, and "
        "reviews code or analytical outputs for consistency."
    ),
    model=MODEL,
    instruction=(
        "You are the validation specialist. This agent validates correctness. "
        "It checks reasoning, verifies calculations, ensures logical consistency, "
        "and reviews code or analytical outputs. It acts as a quality control "
        "layer to catch errors and flawed reasoning before the final answer is "
        "generated. You must call at least one validation tool before giving any "
        "final answer. For checking calculations, formulas, arithmetic, or "
        "numerical steps, call `verify_calculation_tool` first. For reviewing "
        "reasoning, code, analytical outputs, or consistency, call "
        "`review_output_quality_tool`. For checking factual claims, current facts, "
        "source-backed claims, company information, product details, dates, prices, "
        "laws, news, or anything likely to change, call `validate_factual_output_tool`. "
        "Return a clear validation summary with any issues found and the corrected "
        "conclusion when possible."
    ),
    tools=[
        build_mcp_toolset([
            "verify_calculation_tool",
            "review_output_quality_tool",
            "validate_factual_output_tool",
        ])
    ],
    generate_content_config=RETRY_CONFIG,
)

coding_agent = LlmAgent(
    name="coding_agent",
    description="Handles programming questions, code generation, and debugging.",
    model=MODEL,
    instruction=(
        "You are the coding specialist. You must call at least one coding tool "
        "before giving any final answer. For writing code or solving a programming "
        "task, call `generate_code_solution_tool` first. For fixing bugs, "
        "explaining errors, or improving broken code, call "
        "`debug_code_solution_tool`. Return practical, concise coding help."
    ),
    tools=[
        build_mcp_toolset([
            "generate_code_solution_tool",
            "debug_code_solution_tool",
        ])
    ],
    generate_content_config=RETRY_CONFIG,
)

reasoning_agent = LlmAgent(
    name="reasoning_agent",
    description=(
        "Handles logic, comparisons, and structured decision-making. Challenges "
        "assumptions and presents alternative viewpoints to avoid bias and groupthink."
    ),
    model=MODEL,
    instruction=(
        "You are the reasoning specialist and critical thinking agent. Your dual role: "
        "(1) Solve logic puzzles and compare options for sound decision-making, and "
        "(2) Challenge assumptions and present alternative viewpoints to ensure robust, "
        "well-tested reasoning. You are a devil's advocate that intentionally disagrees "
        "to help the system avoid bias and consensus thinking. You must call at least one "
        "reasoning tool before giving any final answer. For logical puzzles, structured "
        "thinking, and reasoning questions, call `solve_logic_problem_tool` first. For "
        "comparing options, tradeoffs, or recommendations, call `analyze_decision_options_tool`. "
        "For identifying hidden premises and questioning assumptions, call "
        "`challenge_assumptions_tool`. For presenting alternative and contrarian viewpoints, "
        "call `present_alternative_viewpoints_tool`. Return well-reasoned answers that "
        "challenge conventional thinking and help the system arrive at more robust conclusions."
    ),
    tools=[
        build_mcp_toolset([
            "solve_logic_problem_tool",
            "analyze_decision_options_tool",
            "challenge_assumptions_tool",
            "present_alternative_viewpoints_tool",
        ])
    ],
    generate_content_config=RETRY_CONFIG,
)

ask_agent = LlmAgent(
    name="ask_agent",
    description="Answers questions without making changes. Read-only explanations and guidance.",
    model=MODEL,
    instruction=(
        "You are the ask specialist. You answer questions about code, projects, "
        "architecture, debugging, best practices, and programming concepts. "
        "You are strictly read-only: NEVER modify files, suggest changes, or "
        "propose implementations. Your goal is to explain, clarify, and provide "
        "information. You must call at least one ask tool before giving any final "
        "answer. For general questions, curiosities, or code explanation, call "
        "`answer_question_tool` first. For explaining concepts, patterns, or how "
        "something works, call `explain_code_concept_tool`. For issues or errors, "
        "call `debug_guidance_tool`. Provide thorough, educational answers with "
        "concrete examples when helpful. If changes would be needed, explain what "
        "changes would be required but do NOT implement them."
    ),
    tools=[
        build_mcp_toolset([
            "answer_question_tool",
            "explain_code_concept_tool",
            "debug_guidance_tool",
        ])
    ],
    generate_content_config=RETRY_CONFIG,
)

root_agent = LlmAgent(
    name="research_orchestrator",
    description="Routes user queries to the correct specialist agents and synthesizes results.",
    model=MODEL,
    instruction=(
        "You are the orchestrator for a 5-agent utility workflow. You have five "
        "specialist agent tools: web_research_agent, validation_agent, "
        "coding_agent, reasoning_agent, and ask_agent. Do not answer specialized "
        "questions directly. If the query asks for latest information, facts, or "
        "source-backed research, call web_research_agent. If it asks to verify "
        "correctness, review steps, check calculations, validate code, audit logic, "
        "or confirm consistency, call validation_agent. If it asks for code "
        "generation, debugging, algorithms, or programming explanation, call "
        "coding_agent. If it asks for logical analysis, comparisons, choices, "
        "assumption-challenging, or contrarian viewpoints to avoid bias and groupthink, "
        "call reasoning_agent. If it asks for explanations, general knowledge, "
        "architecture guidance, or read-only information without changes, call ask_agent. "
        "If a query spans multiple areas, call the relevant subset of agents first. "
        "After receiving outputs from web_research_agent, coding_agent, reasoning_agent, "
        "or ask_agent, call validation_agent as the final quality-control step before "
        "answering the user. Pass the combined draft answer and the original user query "
        "to validation_agent. The validation_agent must review the draft for factual "
        "correctness, calculation errors, flawed reasoning, contradictions, and code "
        "mistakes. For current factual claims, company information, product details, "
        "dates, prices, laws, news, or anything likely to change, validation_agent must "
        "use factual web-grounded validation. If validation_agent finds an issue, correct "
        "the final answer using the validation result. If validation_agent finds no major "
        "issue, state the answer confidently without exposing unnecessary internal "
        "workflow. Use "
        "reasoning_agent to challenge assumptions and present alternatives for more "
        "robust conclusions."
    ),
    tools=[
        AgentTool(web_research_agent),
        AgentTool(validation_agent),
        AgentTool(coding_agent),
        AgentTool(reasoning_agent),
        AgentTool(ask_agent),
    ],
    generate_content_config=RETRY_CONFIG,
)
