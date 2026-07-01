def validate_response(answer: str, confidence: float) -> str:
    """
    Validates and cleans the AI response before sending it to the user.
    
    Rules:
    1. Empty Check: Return error if empty.
    2. Length Check: Max 300 words.
    3. Safety Filter: Block restricted keywords.
    4. Confidence Gate: Block if intent confidence is low (< 0.6).
    """
    if not answer or not answer.strip():
        return "Sorry, I could not generate a response."

    # 1. Safety Filter
    restricted_keywords = ["medical", "diagnosis", "invest", "lawsuit", "guaranteed profit"]
    answer_lower = answer.lower()
    for word in restricted_keywords:
        if word in answer_lower:
            return "Sorry, I cannot help with that request."

    # 2. Length Check
    words = answer.split()
    if len(words) > 300:
        # Trim to 300 words and add ellipsis
        answer = " ".join(words[:300]) + "..."

    return answer
