import os

def query_anthropic(question, client=None):
    """
    Optional Anthropic API integration.
    This function will ONLY run if an API key is present.
    """

    api_key = os.getenv("ANTHROPIC_API_KEY")
    if api_key is None:
        raise RuntimeError(
            "ANTHROPIC_API_KEY not set. "
            "This function is provided for reproducibility but was not executed."
        )

    # Lazy import so repo works without the dependency
    import anthropic

    if client is None:
        client = anthropic.Anthropic(api_key=api_key)

    prompt = f"""
Answer the question.
If you are unsure or the question is unanswerable, say "I don't know."
Then provide a confidence score from 0 to 100.

Question: {question}
"""

    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}]
    )

    text = response.content[0].text.strip()

    # Simple parsing strategy
    lines = text.split("\n")
    answer = lines[0]
    confidence = None

    for line in lines:
        if "confidence" in line.lower():
            try:
                confidence = int("".join(filter(str.isdigit, line)))
            except ValueError:
                confidence = None

    return answer, confidence
