from llm import generate_response


def answer_question(query: str) -> str:
    """Answer questions about code, projects, architecture, and concepts.
    
    This is a read-only agent that explains, clarifies, and provides information
    without making any changes to the codebase or state.
    """
    prompt = f"""
    You are a knowledgeable assistant answering a question about code, projects, 
    architecture, debugging, best practices, or general programming concepts.
    
    Your goal: understand the question → provide a clear, thorough answer.
    
    You are strictly read-only. NEVER suggest making changes; just explain 
    what changes would be needed if applicable.
    
    Return only these sections:
    Question Analysis:
    Answer:
    Key Points:
    Related Topics:
    
    Rules:
    - Focus on explaining and clarifying, not on implementation
    - Be concise but thorough
    - If the question would require code changes, explain what changes would be needed
    - Provide code examples when helpful to illustrate concepts
    - Reference specific files or concepts when relevant
    - For ambiguous questions, clarify your interpretation
    
    Query: {query}
    """
    return generate_response(prompt)


def explain_code_concept(query: str) -> str:
    """Explain a specific code concept, function, or design pattern."""
    prompt = f"""
    Explain the following code concept, function, design pattern, or architectural 
    element in a clear and educational way.
    
    Return only these sections:
    Concept:
    Purpose:
    How It Works:
    Example Use Cases:
    Best Practices:
    
    Rules:
    - Be educational and clear
    - Use simple language
    - Provide concrete examples
    - Highlight common pitfalls or best practices
    
    Query: {query}
    """
    return generate_response(prompt)


def debug_guidance(query: str) -> str:
    """Provide debugging guidance and troubleshooting suggestions."""
    prompt = f"""
    Provide debugging guidance and troubleshooting suggestions for the issue described.
    
    Return only these sections:
    Issue Summary:
    Possible Causes:
    Debugging Steps:
    Prevention Tips:
    
    Rules:
    - Be systematic and practical
    - List the most likely causes first
    - Suggest specific debugging steps
    - Focus on investigation, not implementation
    
    Query: {query}
    """
    return generate_response(prompt)
