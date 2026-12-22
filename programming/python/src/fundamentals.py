def summarize(values: list[float]) -> dict[str, float]:
    if not values:
        raise ValueError("values must not be empty")
    return {"count": float(len(values)), "minimum": min(values),
            "maximum": max(values), "mean": sum(values) / len(values)}

def word_counts(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts
