def normalize_score(distance: float) -> float:
    """
    Convert FAISS distance to a rough confidence score.
    Lower distance = better match.
    """
    confidence = 1 / (1 + distance)
    return float(round(confidence, 3))


def compute_confidence(scored_results):
    if not scored_results:
        return 0.0

    confidences = []
    for _, score in scored_results:
        confidences.append(normalize_score(score))

    avg_conf = sum(confidences) / len(confidences)
    return round(avg_conf, 3)