from llm import generate_response


def generate_code_solution(query: str) -> str:
    prompt = f"""
    Solve the coding request in this query.

    Return only these sections:
    Language:
    Approach:
    Code:
    Notes:

    Rules:
    - Prefer clean, correct, practical code.
    - Keep the explanation concise.
    - If the language is not specified, infer the most reasonable one.

    Query: {query}
    """
    return generate_response(prompt)


def debug_code_solution(query: str) -> str:
    prompt = f"""
    Debug or improve the code/problem in this query.

    Return only these sections:
    Issue:
    Fix:
    Corrected Code:
    Notes:

    Rules:
    - Focus on the main bug or improvement.
    - Keep the explanation concise and useful.

    Query: {query}
    """
    return generate_response(prompt)
