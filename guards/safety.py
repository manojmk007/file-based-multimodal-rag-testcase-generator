def has_sufficient_evidence(retrieved):
    if not retrieved:
        return False

    total_chars = sum(len(c["content"]) for c in retrieved)
    return total_chars > 200
