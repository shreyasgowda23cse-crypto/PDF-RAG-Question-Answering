
def evaluate_retrieval(retrieved_docs, relevant_keywords):
    """
    Evaluate retrieval using keyword-based precision,
    recall and F1 score.
    """

    if not retrieved_docs or not relevant_keywords:
        return {
            "precision": 0.0,
            "recall": 0.0,
            "f1_score": 0.0
        }

    relevant_count = 0

    for doc in retrieved_docs:
        content = doc.page_content.lower()

        if any(keyword.lower() in content for keyword in relevant_keywords):
            relevant_count += 1

    precision = relevant_count / len(retrieved_docs)

    # Count how many expected keywords appear in retrieved documents
    combined_content = " ".join(
        doc.page_content.lower() for doc in retrieved_docs
    )

    matched_keywords = sum(
        1 for keyword in relevant_keywords
        if keyword.lower() in combined_content
    )

    recall = matched_keywords / len(relevant_keywords)

    if precision + recall == 0:
        f1_score = 0.0
    else:
        f1_score = 2 * precision * recall / (precision + recall)

    return {
        "precision": round(precision, 2),
        "recall": round(recall, 2),
        "f1_score": round(f1_score, 2)
    }

def evaluate_faithfulness(answer, retrieved_docs):
    """
    Basic sentence-level keyword overlap check.
    This is a heuristic, not a semantic hallucination detector.
    """

    if not answer.strip() or not retrieved_docs:
        return {
            "faithfulness_score": 0.0,
            "supported_sentences": 0,
            "total_sentences": 0
        }

    context = " ".join(
        doc.page_content.lower() for doc in retrieved_docs
    )

    sentences = [
        sentence.strip()
        for sentence in answer.split(".")
        if sentence.strip()
    ]

    supported_count = 0

    for sentence in sentences:
        words = set(sentence.lower().split())

        # Ignore very short words
        words = {
            word.strip(" ,!?;:()[]{}")
            for word in words
            if len(word) > 3
        }

        if words and any(word in context for word in words):
            supported_count += 1

    score = supported_count / len(sentences) if sentences else 0.0

    return {
        "faithfulness_score": round(score, 2),
        "supported_sentences": supported_count,
        "total_sentences": len(sentences)
    }
