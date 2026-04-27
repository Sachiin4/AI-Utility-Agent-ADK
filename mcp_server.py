from mcp.server.fastmcp import FastMCP

from tools.ask_tools import answer_question, explain_code_concept, debug_guidance
from tools.coding_tools import debug_code_solution, generate_code_solution
from tools.reasoning_tools import (
    analyze_decision_options,
    challenge_assumptions,
    present_alternative_viewpoints,
    solve_logic_problem,
)
from tools.validation_tools import (
    review_output_quality,
    validate_factual_output,
    verify_calculation,
)
from tools.web_research_tools import web_research_company, web_search_recent_updates


mcp = FastMCP(
    "ai-utility-tools",
    instructions=(
        "MCP server exposing web research, validation, coding, reasoning, and ask tools "
        "for ADK specialist agents."
    ),
)


@mcp.tool()
def web_research_company_tool(query: str) -> str:
    """Research company overview, business model, services, updates, and sources."""
    return web_research_company(query)


@mcp.tool()
def web_search_recent_updates_tool(query: str) -> str:
    """Find recent company or topic updates with web-grounded sources."""
    return web_search_recent_updates(query)


@mcp.tool()
def verify_calculation_tool(query: str) -> str:
    """Verify formulas, calculations, numeric steps, and arithmetic correctness."""
    return verify_calculation(query)


@mcp.tool()
def review_output_quality_tool(query: str) -> str:
    """Review reasoning, code, or analytical output for correctness and consistency."""
    return review_output_quality(query)


@mcp.tool()
def validate_factual_output_tool(query: str) -> str:
    """Fact-check an answer or claim against current web-grounded sources."""
    return validate_factual_output(query)


@mcp.tool()
def generate_code_solution_tool(query: str) -> str:
    """Generate code or explain a coding solution for the user's request."""
    return generate_code_solution(query)


@mcp.tool()
def debug_code_solution_tool(query: str) -> str:
    """Debug code, identify likely issues, and propose a corrected solution."""
    return debug_code_solution(query)


@mcp.tool()
def solve_logic_problem_tool(query: str) -> str:
    """Solve logic, reasoning, and structured thinking problems."""
    return solve_logic_problem(query)


@mcp.tool()
def analyze_decision_options_tool(query: str) -> str:
    """Compare options and recommend a reasoned choice."""
    return analyze_decision_options(query)


@mcp.tool()
def challenge_assumptions_tool(query: str) -> str:
    """Challenge assumptions and identify hidden premises in reasoning."""
    return challenge_assumptions(query)


@mcp.tool()
def present_alternative_viewpoints_tool(query: str) -> str:
    """Present alternative and contrarian viewpoints to avoid bias and groupthink."""
    return present_alternative_viewpoints(query)


@mcp.tool()
def answer_question_tool(query: str) -> str:
    """Answer questions about code, projects, architecture, and programming concepts."""
    return answer_question(query)


@mcp.tool()
def explain_code_concept_tool(query: str) -> str:
    """Explain a code concept, function, design pattern, or architectural element."""
    return explain_code_concept(query)


@mcp.tool()
def debug_guidance_tool(query: str) -> str:
    """Provide debugging guidance and troubleshooting suggestions."""
    return debug_guidance(query)


if __name__ == "__main__":
    mcp.run(transport="stdio")
