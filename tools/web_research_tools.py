from llm import CURRENT_DATE, generate_web_grounded_response


def web_research_company(query: str) -> str:
    prompt = f"""
    Use Google Search grounding to research the topic or organization mentioned
    in this query. Your job is to gather relevant, CURRENT information from 2025-2026,
    perform search-like reasoning over the retrieved material, and build a factual
    foundation for the final answer.

    IMPORTANT: Today's date is {CURRENT_DATE}. Search for CURRENT and RECENT information.

    Return only these sections:
    Topic:
    Overview:
    Key Points:
    Recent Updates (2025-2026):
    Sources:

    Rules:
    - Prioritize official sources, primary documentation, regulator filings, and credible publications.
    - Verify important claims against at least two independent sources when possible.
    - Ground every factual claim in retrieved information rather than unsupported assumptions.
    - Do not fill gaps from memory. If sources disagree or are missing, say so.
    - Keep each section concise and factual.
    - Include source links and publication dates in the Sources section.
    - If something is unclear, write: Not clearly available.
    - Explicitly note the date/timeframe of information retrieved.

    Query: {query}
    """
    return generate_web_grounded_response(prompt)


def web_search_recent_updates(query: str) -> str:
    prompt = f"""
    Use Google Search grounding to find the MOST RECENT updates from 2025-2026 for the
    topic in this query. Gather reliable, CURRENT information first, then summarize the
    updates in a grounded and factual way.

    IMPORTANT: Today's date is {CURRENT_DATE}. Search for the latest available updates.
    Exclude outdated information unless it provides essential historical context.

    Return only these sections:
    Topic:
    Latest Updates (2025-2026):
    Timeline:
    Why It Matters:
    Sources:

    Rules:
    - Focus on recent launches, updates, releases, announcements, and source-backed changes.
    - Prefer official sources, primary documentation, regulator filings, and credible publications.
    - Verify important claims against at least two independent sources when possible.
    - Do not fill gaps from memory. If sources disagree or are missing, say so.
    - Include publication dates for all sources to confirm current data.
    - Prefer reliable sources and avoid unsupported inferences.
    - Include source links with publication dates in the Sources section.
    - Keep it concise and factual.
    - If no recent updates are available, explicitly state: "No updates found for 2025-2026".

    Query: {query}
    """
    return generate_web_grounded_response(prompt)
