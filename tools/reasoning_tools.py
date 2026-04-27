from llm import generate_response


def solve_logic_problem(query: str) -> str:
    prompt = f"""
    Solve the logic or reasoning problem in this query.

    Return only these sections:
    Problem:
    Reasoning:
    Final Answer:

    Rules:
    - Be structured and concise.
    - Focus on the key reasoning path.

    Query: {query}
    """
    return generate_response(prompt)


def analyze_decision_options(query: str) -> str:
    prompt = f"""
    Compare the options or decision choices in this query.

    Return only these sections:
    Options:
    Tradeoffs:
    Recommendation:

    Rules:
    - Be balanced and practical.
    - Recommend one option when the query asks for a choice.

    Query: {query}
    """
    return generate_response(prompt)


def challenge_assumptions(query: str) -> str:
    prompt = f"""
    Challenge the assumptions, premises, and beliefs presented in this query.
    Your role is to be a devil's advocate and identify hidden assumptions.

    Return only these sections:
    Original Assumption:
    Hidden Premises:
    Questionable Claims:
    Alternative Interpretations:
    Potential Flaws:

    Rules:
    - Be thorough in identifying unstated assumptions.
    - Question the validity of taken-for-granted premises.
    - Suggest what would need to be true for the assumption to hold.
    - Present constructive criticism, not mere negativity.
    - Help avoid bias and groupthink by challenging conventional thinking.

    Query: {query}
    """
    return generate_response(prompt)


def present_alternative_viewpoints(query: str) -> str:
    prompt = f"""
    Present alternative viewpoints, contrarian perspectives, and opposing viewpoints 
    to the conclusion or recommendation in this query. Intentionally disagree or offer 
    different angles to ensure robust reasoning and avoid consensus bias.

    Return only these sections:
    Original Viewpoint:
    Contrarian Perspective 1:
    Contrarian Perspective 2:
    Contrarian Perspective 3:
    Synthesis & Trade-offs:

    Rules:
    - Present intellectually honest alternative views, not strawman arguments.
    - Each perspective should be well-reasoned and plausible.
    - Explore perspectives that challenge the mainstream conclusion.
    - Help the system arrive at more robust, well-tested answers.
    - Focus on thoughtful disagreement to improve reasoning quality.

    Query: {query}
    """
    return generate_response(prompt)
