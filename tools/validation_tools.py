from llm import CURRENT_DATE, generate_response, generate_web_grounded_response


def verify_calculation(query: str) -> str:
    prompt = f"""
    Verify the calculation, formula, or quantitative steps in this query.

    Return only these sections:
    What Was Checked:
    Is It Correct:
    Issue Found:
    Correct Result:
    Short Explanation:

    Rules:
    - Focus on correctness and numerical validity.
    - If the calculation is correct, say so clearly.
    - If it is incorrect, provide the corrected result.

    Query: {query}
    """
    return generate_response(prompt)


def review_output_quality(query: str) -> str:
    prompt = f"""
    Review the reasoning, code, or analytical output in this query as a quality
    control step.

    Return only these sections:
    What Was Reviewed:
    Main Issues:
    Consistency Check:
    Corrected Conclusion:

    Rules:
    - Check for flawed reasoning, logical gaps, contradictions, and code mistakes.
    - Keep the review practical and concise.
    - If no major issue is found, state that clearly.

    Query: {query}
    """
    return generate_response(prompt)


def validate_factual_output(query: str) -> str:
    prompt = f"""
    Use Google Search grounding to fact-check the answer, claim, or analytical output
    in this query against current reliable sources.

    Today's date is {CURRENT_DATE}.

    Return only these sections:
    What Was Fact-Checked:
    Accuracy Verdict:
    Incorrect or Unsupported Claims:
    Corrected Facts:
    Confidence:
    Sources:

    Rules:
    - Treat this as a final quality-control step before the user sees the answer.
    - Verify factual claims against official sources, primary documentation, regulator
      filings, or credible publications.
    - Prefer current sources and include dates where available.
    - If sources disagree, state the disagreement instead of forcing certainty.
    - If a claim cannot be verified from search-grounded sources, mark it unsupported.
    - Correct any wrong or outdated facts clearly and concisely.

    Query: {query}
    """
    return generate_web_grounded_response(prompt)
