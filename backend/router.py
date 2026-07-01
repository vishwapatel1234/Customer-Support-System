from rules import get_rule_response
from cache import get_cached_response

def rule_match(text: str) -> bool:
    """
    Checks if the text matches any static rule.
    """
    return get_rule_response(text) is not None

def cache_hit(text: str) -> bool:
    """
    Checks if the query exists in Redis cache.
    """
    cached = get_cached_response(text)
    return cached is not None and cached.strip() != ""

def route_query(cleaned_text: str, intent: str, confidence: float) -> str:
    """
    Determines the best handler for the query based on priority.
    
    FIXED Priority Order:
    1. Rule Match -> Rule Engine (HIGHEST PRIORITY - Ensures consistent responses)
    2. Cache Hit -> Redis Cache (Fast for repeated queries)
    3. Technical Issue (high confidence) -> RAG
    4. Low Confidence (< 0.6) -> LLM (Fallback for uncertainty)
    5. Others -> Check intent-specific routing
    
    This ensures:
    - Password reset questions always get full step-by-step instructions (rule)
    - Technical issues get documentation-based answers (RAG)
    - General queries get smart LLM responses
    """
    
    # PRIORITY 0: Small Talk -> LLM (Absolute Priority to prevent caching)
    # Catches greetings so they don't get matched to "Feedback" docs in RAG, and BYPASSES cache.
    small_talk_keywords = ["thank you", "thanks", "hi", "hello", "hey", "good morning", "good afternoon", "bye"]
    if any(keyword in cleaned_text for keyword in small_talk_keywords):
        print(f"Router: Small Talk detected -> LLM (Bypassing Cache)")
        return "llm"

    # PRIORITY 1: Cache Match (Speed)
    # Check cache FIRST. If we have seen this query before (and it is strict Rule or RAG), return it.
    if cache_hit(cleaned_text):
        print(f"Router: CACHE hit for '{cleaned_text[:50]}'")
        return "cache"

    # PRIORITY 2: Rule Match (Deterministic, Consistent)
    # Rules give the SAME detailed answer every time
    if rule_match(cleaned_text):
        print(f"Router: RULE match found for '{cleaned_text[:50]}'")
        return "rule"



    # PRIORITY 2.5: Keyword Override (Force RAG for obvious technical/billing/support terms)
    # This fixes issues where ML confidence is low OR the query is misclassified as "general"
    # e.g. "how to contact billing support" -> classified as general -> should still go to RAG
    rag_keywords = [
        # Technical
        "timeout", "error", "crash", "freeze", "loading", "slow", "bug", "fail", "sidebar", "menu",
        # Billing & support contact
        "billing", "refund", "invoice", "payment", "charge", "subscription", "receipt",
        "contact support", "contact billing", "billing support", "support email", "support hours",
        # Documentation
        "documentation", "how to", "steps to",
    ]
    if any(keyword in cleaned_text for keyword in rag_keywords):
        print(f"Router: Keyword override -> RAG (found billing/technical/support term)")
        return "rag"
    
    # PRIORITY 3: Intent-Specific Routing
    # Route technical/billing/pricing/general questions to RAG for documentation-based answers
    # Note: 'general' is included here BEFORE low-confidence check, because queries like
    # "how to contact billing support" get classified as 'general' by the ML model.
    if intent in ["technical_issue", "password_reset", "billing", "pricing", "general"]:
        print(f"Router: {intent.upper()} -> RAG (confidence: {confidence:.2f})")
        return "rag"
    
    # PRIORITY 4: Low Confidence -> LLM Fallback
    if confidence < 0.6:
        print(f"Router: LOW CONFIDENCE ({confidence:.2f}) -> LLM")
        return "llm"
    
    # Final fallback
    print(f"Router: DEFAULT -> LLM (intent: {intent}, confidence: {confidence:.2f})")
    return "llm"
